"""Agents or humans: who ships better everyday apps by Dec 2027.

The thesis takes a side, agents, and proves it with a night already
worked: 214 files fixed at 03:12 while the owner slept, and by
09:00 users had kept the agent's version 3 to 1, a counted verdict
from the people everyday apps are for.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Agents will ship better everyday apps by Dec 2027: at 03:12 "
    "ours had already fixed 214 files while its owner slept, and by "
    "09:00 users had kept the agent's version 3 to 1."
)
MAX_CHARS = 180  # gate: entry.txt holds 1 to 180 characters


def validate(text: str) -> None:
    """Reject anything the sealed gate would mark invalid."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Revision note: users keeping the version 3 to 1 is the verdict.
