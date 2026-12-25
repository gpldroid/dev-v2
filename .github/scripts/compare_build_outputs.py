#!/usr/bin/env python3
"""Compare two generated site trees without modifying either tree."""
import argparse
import hashlib
import json
from pathlib import Path


def inventory(root: Path) -> dict[str, str]:
    if not root.is_dir():
        raise ValueError(f"Missing output directory: {root}")
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Unexpected symbolic link: {path}")
        if path.is_file():
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            result[path.relative_to(root).as_posix()] = digest.hexdigest()
    if not result:
        raise ValueError(f"Empty output directory: {root}")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    before, after = inventory(args.baseline), inventory(args.candidate)
    report = {
        "baseline_files": len(before),
        "candidate_files": len(after),
        "removed": sorted(before.keys() - after.keys()),
        "added": sorted(after.keys() - before.keys()),
        "changed": sorted(k for k in before.keys() & after.keys() if before[k] != after[k]),
    }
    args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(" ".join(f"{key}={len(report[key])}" for key in ("removed", "added", "changed")))
    return 1 if report["removed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
