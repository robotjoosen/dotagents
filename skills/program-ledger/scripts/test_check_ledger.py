"""Run: python3 -m unittest scripts/test_check_ledger.py (from the skill folder)."""
import subprocess
import tempfile
import unittest
from pathlib import Path

from check_ledger import check

U = "id\tticket\tstate\tbranch\tworker\tmodel\tbrief\n"
L = "unit\tsha\tverdict\tverifier_model\tevidence\n"


SECTIONS = ["Goal", "Acceptance", "Not doing", "Scope", "Context", "Verify", "If blocked", "Rules", "Report"]


def brief(unit="U1", ticket="T1", branch="t1", depends="[]", drop=None):
    head = f"---\nunit: {unit}\nticket: {ticket}\nbranch: {branch}\ndepends_on: {depends}\nbudget: 10 commits\n---\n"
    return head + "".join(f"## {s}\n{s} text.\n\n" for s in SECTIONS if s != drop)


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout.strip()


class CheckLedger(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name) / "state"
        self.repo = str(Path(self.tmp.name) / "repo")
        (self.d / "tickets").mkdir(parents=True)
        (self.d / "briefs").mkdir()
        for f in ("tickets/T1.md", "standing-orders.md"):
            (self.d / f).write_text("x\n")
        (self.d / "briefs/U1.md").write_text(brief())
        subprocess.run(["git", "init", "-q", "-b", "main", self.repo], check=True)
        git(self.repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "a")
        git(self.repo, "branch", "t1")
        self.sha = git(self.repo, "rev-parse", "t1")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, state, ledger_rows, model="opus"):
        (self.d / "units.tsv").write_text(U + f"U1\tT1\t{state}\tt1\tw1\t{model}\tbriefs/U1.md\n")
        (self.d / "ledger.tsv").write_text(L + "".join("\t".join(r) + "\n" for r in ledger_rows))
        return check(self.d, self.repo)

    def test_verified_at_head_passes(self):
        summary, _, errs, _ = self.write("verified", [("U1", self.sha, "pass", "sonnet", "pytest 12 passed")])
        self.assertEqual(errs, [])
        self.assertEqual(summary, "verified=1")

    def test_head_moved_voids_verdict(self):
        old = self.sha
        git(self.repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "b")
        git(self.repo, "branch", "-f", "t1", "HEAD")
        _, _, errs, _ = self.write("verified", [("U1", old, "pass", "sonnet", "ok")])
        self.assertTrue(any("branch head" in e for e in errs), errs)

    def test_same_model_verdict_rejected(self):
        _, _, errs, _ = self.write("verified", [("U1", self.sha, "pass", "opus", "ok")])
        self.assertTrue(any("must differ" in e for e in errs), errs)

    def test_newest_verdict_wins(self):
        rows = [("U1", self.sha, "pass", "sonnet", "ok"), ("U1", self.sha, "fail", "haiku", "Blocker: 500 on empty body")]
        _, _, errs, _ = self.write("verified", rows)
        self.assertTrue(any("newest verdict is fail" in e for e in errs), errs)

    def test_landed_needs_landed_row(self):
        _, _, errs, _ = self.write("landed", [("U1", self.sha, "pass", "sonnet", "ok")])
        self.assertTrue(any("no 'landed' ledger row" in e for e in errs), errs)

    def test_bad_state_and_gate_and_stop(self):
        (self.d / "gates.md").write_text("## G1: keep v1?\nOptions: a) yes b) no\nStatus: open\n")
        (self.d / "standing-orders.md").write_text("STOP: bad migration upstream\n1. ...\n")
        _, open_gates, errs, warns = self.write("done", [])
        self.assertTrue(any("state 'done'" in e for e in errs), errs)
        self.assertTrue(any("no Default:" in e for e in errs), errs)
        self.assertTrue(any("STOP" in w for w in warns), warns)
        self.assertEqual(open_gates, 1)

    def test_gate_default_must_name_an_option(self):
        (self.d / "gates.md").write_text("## G1: stack codes?\nOptions: a) yes b) no\nDefault: none set; ask the human\nStatus: open\n")
        _, _, errs, _ = self.write("draft", [])
        self.assertTrue(any("Default must name" in e for e in errs), errs)

    def gate_errs(self, title, kind, default):
        k = f"Kind: {kind}\n" if kind else ""
        (self.d / "gates.md").write_text(f"## G1: {title}\nOptions: a) yes b) no\n{k}Default: {default}\nStatus: open\n")
        return self.write("draft", [])[2]

    def test_accept_and_release_gates_need_blocking_defaults(self):
        self.assertTrue(any("must default to 'not accepted'" in e for e in self.gate_errs("Accept ADR 0003?", "accept", "a, accept")))
        self.assertEqual(self.gate_errs("Accept ADR 0003?", "accept", "not accepted, taken if there is no answer"), [])
        self.assertTrue(any("must default to 'do not release'" in e for e in self.gate_errs("Release batch B3?", "release", "a, release all")))
        self.assertEqual(self.gate_errs("Release batch B3?", "release", "do not release"), [])
        self.assertEqual(self.gate_errs("Release batch B3?", "release", "b, do not release, taken if there is no answer"), [])
        self.assertTrue(any("must default" in e for e in self.gate_errs("Release batch B3?", "release", "a, release all")))

    def test_kind_required_when_title_names_accept_or_release(self):
        self.assertTrue(any("no Kind: line" in e for e in self.gate_errs("Accept the specs?", None, "a")))
        self.assertTrue(any("no Kind: line" in e for e in self.gate_errs("Keep v1 for one release?", None, "a")))
        self.assertEqual(self.gate_errs("Keep v1 for one release?", "question", "a"), [])
        self.assertEqual(self.gate_errs("Keep the v1 endpoint?", None, "a"), [])
        self.assertTrue(any("Kind must be" in e for e in self.gate_errs("Ship it?", "approve", "a")))

    def test_same_model_pass_gives_no_move_to_verified_hint(self):
        _, _, errs, warns = self.write("needs-verify", [("U1", self.sha, "pass", "opus", "ok")])
        self.assertFalse(any("move it to verified" in w for w in warns), warns)

    def test_one_ticket_two_units_and_brief_required_when_queued(self):
        (self.d / "units.tsv").write_text(U + "U1\tT1\tqueued\t\t\t\tbriefs/U1.md\nU2\tT1\tqueued\t\t\t\tbriefs/U2.md\n")
        (self.d / "ledger.tsv").write_text(L)
        summary, _, errs, _ = check(self.d, self.repo)
        self.assertEqual(summary, "queued=2")
        self.assertEqual([e for e in errs if "U2" in e and "brief" in e].__len__(), 1, errs)
        self.assertFalse(any("U1" in e for e in errs), errs)

    def test_brief_missing_section_or_front_matter(self):
        (self.d / "briefs/U1.md").write_text(brief(drop="If blocked"))
        _, _, errs, _ = self.write("queued", [])
        self.assertTrue(any("'## If blocked' is missing" in e for e in errs), errs)
        (self.d / "briefs/U1.md").write_text("GOAL  build it\n")
        _, _, errs, _ = self.write("queued", [])
        self.assertTrue(any("no front matter" in e for e in errs), errs)

    def test_draft_brief_is_not_checked(self):
        (self.d / "briefs/U1.md").write_text("notes so far\n")
        _, _, errs, _ = self.write("draft", [])
        self.assertEqual(errs, [])

    def test_brief_branch_and_ticket_must_match_units(self):
        (self.d / "briefs/U1.md").write_text(brief(ticket="T9", branch="other"))
        _, _, errs, _ = self.write("running", [])
        self.assertTrue(any("ticket 'T9'" in e for e in errs), errs)
        self.assertTrue(any("branch 'other'" in e for e in errs), errs)

    def test_dependency_must_be_landed_before_queued(self):
        (self.d / "briefs/U2.md").write_text(brief(unit="U2", branch="t2", depends="[U1]"))
        (self.d / "units.tsv").write_text(U + "U1\tT1\trunning\tt1\tw1\topus\tbriefs/U1.md\nU2\tT1\tqueued\t\t\t\tbriefs/U2.md\n")
        (self.d / "ledger.tsv").write_text(L)
        _, _, errs, _ = check(self.d, self.repo)
        self.assertTrue(any("dependency U1 is running" in e for e in errs), errs)
        (self.d / "briefs/U2.md").write_text(brief(unit="U2", branch="t2", depends="\n  - U7"))
        _, _, errs, _ = check(self.d, self.repo)
        self.assertTrue(any("unknown unit 'U7'" in e for e in errs), errs)


if __name__ == "__main__":
    unittest.main()
