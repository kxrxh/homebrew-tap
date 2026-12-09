import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("update_mnevo.py")
CASK = '''cask "mnevo" do
  version "0.3.1"
  sha256 "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
  url "https://github.com/kxrxh/mnevo/releases/download/v#{version}/Mnevo-#{version}-arm64-local.dmg"
  app "Mnevo.app"
end
'''


class UpdateMnevoTests(unittest.TestCase):
    def run_update(self, release, cask=CASK):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "Casks", "mnevo.rb")
            path.parent.mkdir()
            path.write_text(cask)
            result = subprocess.run(
                [sys.executable, str(SCRIPT)],
                input=json.dumps(release),
                cwd=directory,
                text=True,
                capture_output=True,
            )
            return result, path.read_text()

    def release(self, version="0.3.2"):
        return {
            "tag_name": f"v{version}",
            "draft": False,
            "prerelease": False,
            "assets": [{
                "name": f"Mnevo-{version}-arm64-local.dmg",
                "digest": "sha256:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb",
            }],
        }

    def test_updates_version_and_asset_checksum(self):
        result, cask = self.run_update(self.release())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('version "0.3.2"', cask)
        self.assertIn('sha256 "' + "b" * 64 + '"', cask)
        self.assertIn('  app "Mnevo.app"\nend\n', cask)

    def test_current_or_older_release_leaves_cask_unchanged(self):
        for version in ["0.3.1", "0.3.0"]:
            with self.subTest(version=version):
                result, cask = self.run_update(self.release(version))
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(cask, CASK)

    def test_compares_version_components_numerically(self):
        result, cask = self.run_update(self.release("0.3.10"), CASK.replace("0.3.1", "0.3.9"))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('version "0.3.10"', cask)

    def test_rejects_missing_or_invalid_asset_without_changing_cask(self):
        for assets in [[], [{"name": "Mnevo-0.3.2-arm64-local.dmg", "digest": "sha256:invalid"}]]:
            with self.subTest(assets=assets):
                release = self.release()
                release["assets"] = assets
                result, cask = self.run_update(release)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(cask, CASK)

    def test_rejects_unstable_or_invalid_release_without_changing_cask(self):
        for fields in [{"draft": True}, {"prerelease": True}, {"tag_name": "v0.3.2-rc1"}]:
            with self.subTest(fields=fields):
                release = self.release()
                release.update(fields)
                result, cask = self.run_update(release)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(cask, CASK)


if __name__ == "__main__":
    unittest.main()
