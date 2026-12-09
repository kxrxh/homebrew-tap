import json
from pathlib import Path
import re
import sys


def main():
    release = json.load(sys.stdin)
    tag = re.fullmatch(r"v(\d+\.\d+\.\d+)", release.get("tag_name", ""))
    if not tag or release.get("draft") or release.get("prerelease"):
        sys.exit("Expected a published stable Mnevo release")
    version = tag[1]
    path = Path("Casks/mnevo.rb")
    source = path.read_text()
    current = re.search(r'^  version "(\d+\.\d+\.\d+)"$', source, re.MULTILINE)
    checksum = re.search(r'^  sha256 "[0-9a-f]{64}"$', source, re.MULTILINE)
    if not current or not checksum:
        sys.exit("Could not find the Mnevo cask version and checksum")
    if tuple(map(int, version.split("."))) <= tuple(map(int, current[1].split("."))):
        print(f"Mnevo {current[1]} is already current")
        return

    name = f"Mnevo-{version}-arm64-local.dmg"
    assets = [asset for asset in release.get("assets", []) if asset.get("name") == name]
    asset_digest = (assets[0].get("digest") or "") if len(assets) == 1 else ""
    digest = re.fullmatch(r"sha256:([0-9a-f]{64})", asset_digest)
    if not digest:
        sys.exit("Release is missing the Apple Silicon DMG or its SHA-256 digest")

    updated = source.replace(current[0], f'  version "{version}"', 1)
    updated = updated.replace(checksum[0], f'  sha256 "{digest[1]}"', 1)
    path.write_text(updated)
    print(f"Updated Mnevo cask to {version}")


if __name__ == "__main__":
    main()
