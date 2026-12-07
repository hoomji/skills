import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class InstallTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        shutil.copy2(ROOT / "install.sh", self.root / "install.sh")

    def add_skill(self, category, name):
        folder = self.root / "skills" / category / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text("# Fixture\n")
        return folder

    def install(self):
        return subprocess.run(
            ["bash", str(self.root / "install.sh")],
            env={**os.environ, "HOME": str(self.home)},
            capture_output=True, text=True, check=False,
        )

    def test_collision_stops_before_linking_either_agent(self):
        first = self.add_skill("one", "same-name")
        second = self.add_skill("two", "same-name")
        self.add_skill("other", "unrelated")
        existing = self.home / ".claude" / "skills" / "same-name"
        existing.parent.mkdir(parents=True)
        existing.symlink_to(first, target_is_directory=True)

        result = self.install()

        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Duplicate installed skill name "same-name"', result.stderr)
        self.assertIn(str(first), result.stderr)
        self.assertIn(str(second), result.stderr)
        self.assertEqual(existing.resolve(), first)
        self.assertEqual(list(existing.parent.iterdir()), [existing])
        self.assertFalse((self.home / ".agents").exists())

    def test_distinct_names_link_to_both_agents_on_repeated_install(self):
        first = self.add_skill("one", "first")
        second = self.add_skill("category with spaces", "second")
        for _ in range(2):
            result = self.install()
            self.assertEqual(result.returncode, 0, result.stderr)
            for agent in (".agents", ".claude"):
                links = self.home / agent / "skills"
                self.assertEqual({p.name for p in links.iterdir()}, {"first", "second"})
                self.assertEqual((links / "first").resolve(), first)
                self.assertEqual((links / "second").resolve(), second)
