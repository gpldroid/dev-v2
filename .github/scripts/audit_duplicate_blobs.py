#!/usr/bin/env python3
"""Report tracked files with identical Git blob IDs. Never deletes files."""
import argparse
import collections
import json
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Emit machine-readable groups")
    args = parser.parse_args()
    raw = subprocess.check_output(["git", "ls-files", "--stage", "-z"])
    groups = collections.defaultdict(list)
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        metadata, path = entry.split(b"\t", 1)
        mode, blob, stage = metadata.split()
        if stage != b"0" or mode not in (b"100644", b"100755"):
            continue
        groups[blob.decode("ascii")].append(path.decode("utf-8", "surrogateescape"))
    duplicates = sorted(
        (sorted(paths) for paths in groups.values() if len(paths) > 1),
        key=lambda paths: paths[0],
    )
    if args.json:
        print(json.dumps(duplicates, ensure_ascii=True, indent=2))
    else:
        for paths in duplicates:
            print("\n".join(paths))
            print()
        print(f"{len(duplicates)} identical-blob groups; review references before deletion.")


if __name__ == "__main__":
    main()
