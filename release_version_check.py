"""Compare release versions across package manifests and an optional tag."""

import argparse
import json
from pathlib import Path
import sys


def read_version(path: Path) -> str:
    if path.name == "package.json":
        metadata = json.loads(path.read_text(encoding="utf-8"))
        version = metadata.get("version") if isinstance(metadata, dict) else None
    elif path.name == "VERSION":
        version = path.read_text(encoding="utf-8").strip()
    else:
        raise ValueError("expected package.json or VERSION")

    if not isinstance(version, str) or not version or any(char.isspace() for char in version):
        raise ValueError("expected a non-empty version without whitespace")
    return version


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifests", nargs="+", type=Path)
    parser.add_argument("--tag", help="Expected release tag, optionally prefixed with v")
    args = parser.parse_args()

    versions = []
    for manifest in args.manifests:
        try:
            versions.append((str(manifest), read_version(manifest)))
        except (OSError, ValueError) as error:
            print(f"{manifest}: {error}", file=sys.stderr)
            return 2

    if args.tag is not None:
        tag_version = args.tag.removeprefix("v")
        if not tag_version or any(char.isspace() for char in tag_version):
            parser.error("--tag must contain a version without whitespace")
        versions.append(("release tag", tag_version))

    if len({version for _, version in versions}) == 1:
        print(f"Release versions match ({versions[0][1]}).")
        return 0

    print("Release versions differ.", file=sys.stderr)
    for source, version in versions:
        print(f"  {source}: {version}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
