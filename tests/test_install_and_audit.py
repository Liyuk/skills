import tempfile
import unittest
from pathlib import Path

from scripts import audit_descriptions, install

ROOT = Path(__file__).resolve().parents[1]


class InstallAndAuditTests(unittest.TestCase):
    def test_all_bundles_reference_known_catalog_skills(self):
        names = set(install.load_catalog_names(ROOT))
        for bundle, members in install.BUNDLES.items():
            unknown = set(members) - names
            self.assertEqual(unknown, set(), f"bundle {bundle} has unknown skills: {unknown}")

    def test_install_copy_and_symlink_in_temp_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            actions = install.install_skills(["ask-liyuk"], dest, root=ROOT, symlink=True)
            self.assertEqual(len(actions), 1)
            self.assertTrue((dest / "ask-liyuk").is_symlink())
            self.assertTrue((dest / "ask-liyuk" / "SKILL.md").is_file())

            # Second call without --force skips existing
            skipped = install.install_skills(["ask-liyuk"], dest, root=ROOT, symlink=False)
            self.assertTrue(skipped[0].startswith("skip (exists):"))

            # With --force replaces symlink with copy
            replaced = install.install_skills(["ask-liyuk"], dest, root=ROOT, symlink=False, force=True)
            self.assertTrue(replaced[0].startswith("copy:"))
            self.assertFalse((dest / "ask-liyuk").is_symlink())
            self.assertTrue((dest / "ask-liyuk" / "SKILL.md").is_file())

    def test_description_audit_passes_current_repo(self):
        self.assertEqual(audit_descriptions.audit(ROOT), [])


if __name__ == "__main__":
    unittest.main()
