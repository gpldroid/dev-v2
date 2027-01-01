#!/usr/bin/env python3
"""Backward-compatible entry point for the current eight-parent taxonomy validator."""
from __future__ import annotations

from validate_eight_parent_taxonomy import main


if __name__ == "__main__":
    raise SystemExit(main())
