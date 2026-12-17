"""Run: python3 -m unittest scripts/test_check_ledger.py (from the skill folder)."""
import subprocess
import tempfile
import unittest
from pathlib import Path

from check_ledger import check

U = "id\tstate\tbranch\tworker\tmodel\tticket\tbrief\n"
L = "ticket\tsha\tverdict\tverifier_model\tevidence\n"


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, check=True).stdout.strip()


class CheckLedger(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name) / "state"
        self.repo = str(Path(self.tmp.name) / "repo")
        (self.d / "tickets").mkdir(parents=True)
        (self.d / "briefs").mkdir()
        for f in ("tickets/T1.md", "briefs/T1.md", "standing-orders.md"):
            (self.d / f).write_text("x\n")
        subprocess.run(["git", "init", "-q", "-b", "main", self.repo], check=True)
        git(self.repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "a")
        git(self.repo, "branch", "t1")
        self.sha = git(self.repo, "rev-parse", "t1")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, state, ledger_rows, model="opus"):
        (self.d / "units.tsv").write_text(U + f"T1\t{state}\tt1\tw1\t{model}\ttickets/T1.md\tbriefs/T1.md\n")
        (self.d / "ledger.tsv").write_text(L + "".join("\t".join(r) + "\n" for r in ledger_rows))
        return check(self.d, self.repo)

    def test_verified_at_head_passes(self):
        summary, _, errs, _ = self.write("verified", [("T1", self.sha, "pass", "sonnet", "pytest 12 passed")])
        self.assertEqual(errs, [])
        self.assertEqual(summary, "verified=1")

    def test_head_moved_voids_verdict(self):
        old = self.sha
        git(self.repo, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "b")
        git(self.repo, "branch", "-f", "t1", "HEAD")
        _, _, errs, _ = self.write("verified", [("T1", old, "pass", "sonnet", "ok")])
        self.assertTrue(any("branch head" in e for e in errs), errs)

    def test_same_model_verdict_rejected(self):
        _, _, errs, _ = self.write("verified", [("T1", self.sha, "pass", "opus", "ok")])
        self.assertTrue(any("must differ" in e for e in errs), errs)

    def test_newest_verdict_wins(self):
        rows = [("T1", self.sha, "pass", "sonnet", "ok"), ("T1", self.sha, "fail", "haiku", "Blocker: 500 on empty body")]
        _, _, errs, _ = self.write("verified", rows)
        self.assertTrue(any("newest verdict is fail" in e for e in errs), errs)

    def test_landed_needs_landed_row(self):
        _, _, errs, _ = self.write("landed", [("T1", self.sha, "pass", "sonnet", "ok")])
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
        _, _, errs, _ = self.write("hardened", [])
        self.assertTrue(any("Default must name" in e for e in errs), errs)

    def test_same_model_pass_gives_no_move_to_verified_hint(self):
        _, _, errs, warns = self.write("needs-verify", [("T1", self.sha, "pass", "opus", "ok")])
        self.assertFalse(any("move it to verified" in w for w in warns), warns)


if __name__ == "__main__":
    unittest.main()
