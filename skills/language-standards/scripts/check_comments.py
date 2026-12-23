"""Fail when a change adds a code comment that no language standard or tool asks for.

Usage: python3 check_comments.py [--base REF] [--repo DIR] [--allow REGEX ...]
       python3 check_comments.py --selftest

Checks the lines added since the merge base of REF (default HEAD) and HEAD, untracked files
included, in Python, Go, PHP, JavaScript and TypeScript. Other file types are counted as not
checked. Needs git 2.30 or later.

Allowed: directives a tool reads, licence headers, Go doc comments on a package or an
exported name, PHPDoc with a type tag, and whatever --allow matches at the start of the
comment text (a project convention). Python docstrings are not comments.

Exit code: 0 clean, 1 comments found, 2 a file could not be read as its language.
"""

import argparse
import io
import re
import subprocess
import sys
import tempfile
import tokenize
from dataclasses import dataclass
from pathlib import Path

LANGUAGES = {
    ".py": "python",
    ".pyi": "python",
    ".go": "go",
    ".php": "php",
    ".js": "js",
    ".jsx": "js",
    ".mjs": "js",
    ".cjs": "js",
    ".ts": "js",
    ".tsx": "js",
    ".mts": "js",
    ".cts": "js",
}
LICENCE = re.compile(r"(SPDX-License-Identifier:|Copyright\b)")
DIRECTIVES = {
    "python": re.compile(
        r"(!|.*?coding[:=]\s*[-\w.]+|noqa\b|type:|pyright:|mypy:|ruff:|fmt:|isort:|pragma:|pylint:|nosec\b|/// )"
    ),
    "go": re.compile(r"(//go:|//\s*nolint\b|//lint:|//export |//\s*\+build |//line |// Code generated .* DO NOT EDIT)"),
    "php": re.compile(r"(phpcs:|@phpstan-|@psalm-|@codeCoverageIgnore)"),
    "js": re.compile(
        r"(eslint-|@ts-|prettier-ignore|biome-ignore|istanbul |v8 ignore|c8 ignore|webpack\w+:"
        r"|@vite-ignore|/\s*<(reference|amd)|[@#]__PURE__|[@#]__NO_SIDE_EFFECTS__|# sourceMappingURL=|@jsx)"
    ),
}
BLOCK_DIRECTIVES = {
    "python": re.compile(r"/// \w"),
    "go": re.compile(r"(Unordered output|Output):"),
}
JS_CONFIG = re.compile(r"/\*\s*(eslint|globals?|exported) ")
PHPDOC_TYPE = re.compile(
    r"@(var|param|return|template|throws|extends|implements|use|mixin|method|property|phpstan-|psalm-)"
)
GO_EXPORTED = re.compile(r"(package\s|func\s+(\([^)]*\)\s*)?[A-Z]|(type|var|const)\s+([A-Z]|\())")
GO_MEMBER = re.compile(r"\s+[A-Z]\w*")
REGEX_AFTER_WORD = re.compile(r"\b(return|typeof|case|in|of|delete|void|throw|await|yield)$")


@dataclass
class Comment:
    first: int
    last: int
    raw: str
    own_line: bool

    @property
    def text(self):
        body = re.sub(r"^(//|/\*+|#)", "", self.raw)
        return re.sub(r"\*+/$", "", body).lstrip(" \t\r\n*").rstrip()


def python_comments(source):
    found = []
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        if token.type == tokenize.COMMENT:
            line = token.start[0]
            found.append(Comment(line, line, token.string, not token.line[: token.start[1]].strip()))
    return found


class Scanner:
    def __init__(self, source, language):
        self.source = source
        self.language = language
        self.position = 0
        self.comments = []

    def scan(self):
        if self.language == "php":
            while self.skip_past("<?", missing_ok=True):
                self.code(end="?>")
        else:
            self.code()
        return self.comments

    def at(self, text):
        return self.source.startswith(text, self.position)

    def skip_past(self, text, missing_ok=False):
        index = self.source.find(text, self.position)
        if index < 0:
            if not missing_ok:
                raise ValueError(f"no closing {text!r}")
            self.position = len(self.source)
            return False
        self.position = index + len(text)
        return True

    def code(self, end=None):
        depth = 0
        while self.position < len(self.source):
            if end and depth == 0 and self.at(end):
                self.position += len(end)
                return
            char = self.source[self.position]
            if self.at("/*"):
                self.block_comment()
            elif self.line_comment_starts():
                self.line_comment()
            elif char in "\"'":
                self.quoted(char)
            elif char == "`":
                self.backquoted()
            elif self.language == "php" and self.at("<<<"):
                self.heredoc()
            elif char == "/" and self.regex_starts():
                self.regex()
            else:
                if end == "}":
                    depth += {"{": 1, "}": -1}.get(char, 0)
                self.position += 1
        if end == "}":
            raise ValueError("unclosed template expression")

    def line_comment_starts(self):
        if self.language == "php" and self.at("#"):
            return not self.at("#[")
        if self.language == "js" and self.position == 0 and self.at("#!"):
            return False
        return self.at("//") and self.source[self.position - 1 : self.position] != ":"

    def add(self, start):
        before = self.source.rfind("\n", 0, start) + 1
        first = self.source.count("\n", 0, start) + 1
        raw = self.source[start : self.position].rstrip("\r")
        own_line = not self.source[before:start].strip()
        self.comments.append(Comment(first, first + raw.count("\n"), raw, own_line))

    def block_comment(self):
        start = self.position
        self.position += 2
        self.skip_past("*/")
        self.add(start)

    def line_comment(self):
        start = self.position
        stop = r"\n|\?>" if self.language == "php" else r"\n"
        match = re.compile(stop).search(self.source, start)
        self.position = match.start() if match else len(self.source)
        self.add(start)

    def quoted(self, quote):
        self.position += 1
        while self.position < len(self.source):
            char = self.source[self.position]
            if char == "\n" and self.language != "php":
                return
            self.position += 2 if char == "\\" else 1
            if char == quote:
                return

    def backquoted(self):
        self.position += 1
        if self.language == "go":
            self.skip_past("`")
            return
        while self.position < len(self.source):
            if self.at("\\"):
                self.position += 2
            elif self.at("`"):
                self.position += 1
                return
            elif self.language == "js" and self.at("${"):
                self.position += 2
                self.code(end="}")
            else:
                self.position += 1
        raise ValueError("unclosed backquote")

    def heredoc(self):
        match = re.compile(r"<<<[ \t]*([\"']?)(\w+)\1\r?\n").match(self.source, self.position)
        if not match:
            self.position += 3
            return
        close = re.compile(rf"^[ \t]*{match.group(2)}\b", re.MULTILINE).search(self.source, match.end())
        if not close:
            raise ValueError("unclosed heredoc")
        self.position = close.end()

    def regex_starts(self):
        if self.language != "js":
            return False
        before = self.source[max(0, self.position - 80) : self.position].rstrip()
        return (
            not before
            or before[-1] in "(,=:[!&|?{;+-*%~^"
            or before.endswith("=>")
            or bool(REGEX_AFTER_WORD.search(before))
        )

    def regex(self):
        self.position += 1
        in_class = False
        while self.position < len(self.source):
            char = self.source[self.position]
            if char == "\n":
                return
            self.position += 2 if char == "\\" else 1
            if char == "[":
                in_class = True
            elif char == "]":
                in_class = False
            elif char == "/" and not in_class:
                return


def blocks(comments):
    grouped = []
    for comment in comments:
        previous = grouped[-1][-1] if grouped else None
        joined = previous and previous.own_line and comment.own_line and comment.first == previous.last + 1
        if joined:
            grouped[-1].append(comment)
        else:
            grouped.append([comment])
    return grouped


def is_go_doc(block, lines):
    if not block[0].own_line or block[-1].last >= len(lines):
        return False
    following = lines[block[-1].last]
    if GO_EXPORTED.match(following) or following.startswith('import "C"'):
        return True
    if not GO_MEMBER.match(following):
        return False
    owner = next((line for line in reversed(lines[: block[0].first - 1]) if re.match(r"[a-z})]", line)), "")
    return bool(re.match(r"(type|var|const)\b", owner))


def unwanted(source, language, added, allow=()):
    comments = python_comments(source) if language == "python" else Scanner(source, language).scan()
    lines = source.splitlines()
    result = []
    for block in blocks(comments):
        head = block[0].text
        whole_block = BLOCK_DIRECTIVES.get(language)
        if LICENCE.match(head) or (whole_block and whole_block.match(head)):
            continue
        if language == "go" and is_go_doc(block, lines):
            continue
        for comment in block:
            if not added.intersection(range(comment.first, comment.last + 1)):
                continue
            directive = comment.raw if language == "go" else comment.text
            if DIRECTIVES[language].match(directive) or any(rule.match(comment.text) for rule in allow):
                continue
            if language == "js" and JS_CONFIG.match(comment.raw):
                continue
            if language == "php" and comment.raw.startswith("/**") and PHPDOC_TYPE.search(comment.raw):
                continue
            result.append(comment)
    return result


def git(repo, *args):
    command = ["git", "-C", str(repo), "-c", "core.quotePath=false", *args]
    return subprocess.run(command, check=True, capture_output=True, text=True, errors="replace").stdout


def added_lines(repo, base):
    changed = {}
    current = None
    options = ["--unified=0", "--no-color", "--no-ext-diff", "--src-prefix=a/", "--dst-prefix=b/", "--relative"]
    for line in git(repo, "diff", *options, "--merge-base", base, "--").splitlines():
        if line.startswith("diff --git "):
            current = None
        elif line.startswith("+++ b/") and current is None:
            current = changed.setdefault(line[6:].rstrip("\t"), set())
        elif current is not None and (match := re.match(r"@@ -\S+ \+(\d+)(?:,(\d+))? @@", line)):
            start, count = int(match.group(1)), int(match.group(2) or 1)
            current.update(range(start, start + count))
    for name in git(repo, "ls-files", "--others", "--exclude-standard", "-z").split("\0"):
        if name:
            changed[name] = None
    return changed


def check(repo, base, allow=()):
    found, unreadable, checked, skipped = [], [], 0, 0
    for name, added in sorted(added_lines(repo, base).items()):
        path = Path(repo) / name
        language = LANGUAGES.get(path.suffix)
        if not language or not path.is_file():
            skipped += 1
            continue
        try:
            source = path.read_text(encoding="utf-8")
            lines = added if added is not None else set(range(1, source.count("\n") + 2))
            found += [(name, comment) for comment in unwanted(source, language, lines, allow)]
            checked += 1
        except (ValueError, SyntaxError, tokenize.TokenError) as error:
            unreadable.append((name, error))
    return found, unreadable, checked, skipped


SAMPLES = [
    ("python", "x = 1  # why\n", 1),
    ("python", '"""Doc # not a comment."""\ns = "# no"\n', 0),
    ("python", "#!/usr/bin/env python3\nimport os  # noqa: F401\n", 0),
    ("python", "# /// script\n# dependencies = []\n# ///\nx = 1\n", 0),
    ("python", "# see the noqa rule\nx = 1\n", 1),
    ("go", "// Package a does things.\npackage a\n\n// Run runs.\nfunc Run() {}\n", 0),
    ("go", "package a\n\n// run runs.\nfunc run() {}\n", 1),
    ("go", "package a\n\nfunc Run() {\n\t// Stop now\n\tStop()\n}\n", 1),
    ("go", "package a\n\ntype T struct {\n\t// Name is shown.\n\tName string\n}\n", 0),
    ("go", 'package a\n\n//go:embed x\nvar x = `// no`\nvar u = "http://a"\n', 0),
    ("go", "package a\n\nfunc ExampleRun() {\n\tRun()\n\t// Output:\n\t// done\n}\n", 0),
    ("go", "package a\n\n// line by line\nvar x = 1\n", 1),
    ("python", "# Output: a list\nx = 1\n", 1),
    ("js", "/* global window */\nf()\n// global state\ng()\n", 1),
    ("php", "<p>// text</p>\n<?php\n$a = '# no'; // why\n", 1),
    ("php", "<?php\n#[Route('/')]\n/** @var list<int> $a */\n$b = <<<X\n// no\nX;\n", 0),
    ("php", "<?php\n/** Returns the name. */\nfunction f() {}\n", 1),
    ("js", "const a = `// ${b /* why */} \\` //`; const u = 'http://a'\n", 1),
    ("js", "const r = /['\"/*]/.test(s) // why\n", 1),
    ("js", "// @ts-expect-error old types\nf(1 / 2, '//')\n", 0),
    ("js", "const v = <a href={u}>don't</a>\n/* gone */\n", 1),
]


def selftest():
    failures = []
    for language, source, expected in SAMPLES:
        actual = len(unwanted(source, language, set(range(1, 99))))
        if actual != expected:
            failures.append(f"{language}: expected {expected}, got {actual}: {source!r}")
    with tempfile.TemporaryDirectory() as folder:
        repo = Path(folder)
        git(repo, "init", "-q")
        (repo / "old.py").write_text("# old\nx = 1\n")
        git(repo, "add", ".")
        git(repo, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "base")
        (repo / "old.py").write_text("# old\nx = 1\ny = 2  # new\n")
        (repo / "new é.go").write_text("package a\n\n// hidden\nvar x = 1\n")
        found, unreadable, checked, _ = check(repo, "HEAD")
        if [(name, c.first) for name, c in found] != [("new é.go", 3), ("old.py", 3)] or unreadable or checked != 2:
            failures.append(f"diff: {found} {unreadable} {checked}")
        if len(check(repo, "HEAD", [re.compile("new")])[0]) != 1:
            failures.append("--allow is ignored")
        git(repo, "branch", "feature")
        (repo / "old.py").write_text("x = 1\n")
        git(repo, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qam", "base drops a comment")
        git(repo, "branch", "moved")
        git(repo, "checkout", "-q", "feature")
        (repo / "old.py").write_text("# old\nx = 1\ny = 2  # new\n")
        found = check(repo, "moved")[0]
        if [(name, c.first) for name, c in found] != [("new é.go", 3), ("old.py", 3)]:
            failures.append(f"moved base: {found}")
    print("\n".join(failures) or f"selftest passed, {len(SAMPLES)} samples")
    return 1 if failures else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base", default="HEAD")
    parser.add_argument("--repo", default=".")
    parser.add_argument("--allow", action="append", default=[], type=re.compile, metavar="REGEX")
    parser.add_argument("--selftest", action="store_true")
    options = parser.parse_args()
    if options.selftest:
        return selftest()
    try:
        found, unreadable, checked, skipped = check(options.repo, options.base, options.allow)
    except subprocess.CalledProcessError as error:
        print(error.stderr.strip(), file=sys.stderr)
        return 2
    for name, comment in found:
        print(f"{name}:{comment.first}: {comment.raw.splitlines()[0][:100]}")
    for name, error in unreadable:
        print(f"{name}: not readable: {error}")
    print(f"{checked} files checked, {skipped} not checked, {len(found)} new comments")
    return 2 if unreadable else 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
