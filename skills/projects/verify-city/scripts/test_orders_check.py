"""verify-city orders exec-target checks (ci-flj4fyz). Run: python3 -m unittest test_orders_check"""
import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pathlib import Path
import orders_check as oc


class ExecTargets(unittest.TestCase):
    def targets(self, cmd):
        root = Path(tempfile.mkdtemp())
        (root / "orders").mkdir()
        return list(oc.City(root).targets(cmd, root / "orders/x.toml"))

    def test_a_shell_builtin_is_not_looked_up_on_path(self):
        # orders/local-shadow.toml (2026-12-07): `export HOME=...; python3 ...` read as "`export` not on PATH"
        got = self.targets("export HOME=/home/u; python3 $GC_CITY_PATH/dispatch/free-shadow.py run")
        self.assertEqual([k for _, k in got], ["script"])
        self.assertTrue(got[0][0].endswith("/dispatch/free-shadow.py"))

    def test_a_command_that_is_not_a_builtin_still_needs_path(self):
        self.assertEqual(self.targets("cd /x && no-such-tool --flag"), [("no-such-tool", "path-cmd")])


if __name__ == "__main__":
    unittest.main()
