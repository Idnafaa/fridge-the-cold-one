"""Emit one put-upon refrigerator complaint for the make.fun judge.

The program is deliberately tiny: it validates the chosen line against
the contest rules, resolves the output folder the harness provides, and
writes the line, newline-terminated, as ``entry.txt``.
"""

import os
from pathlib import Path

CAP = 139  # characters, per the bounty brief

# Picked from eight candidates (see the build notes): a concrete,
# long-nursed grudge, with the double meaning saved for the last words.
COMPLAINT = (
    "It's 2 a.m. Behind the pickles sits a sauce older than your "
    "relationship, and somehow I'm the cold one."
)


def check(line: str) -> str:
    """Return ``line`` unchanged if it obeys the one-line cap."""
    if not line.strip():
        raise ValueError("the fridge must actually say something")
    if "\n" in line or "\r" in line:
        raise ValueError("one grumble, one line")
    if len(line) > CAP:
        raise ValueError(f"{len(line)} characters exceeds the {CAP} cap")
    return line


def destination() -> Path:
    """Pick the first output directory the environment offers."""
    configured = os.getenv("MAKEFUN_OUTPUT_DIR") or os.getenv("OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    destination().write_text(check(COMPLAINT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
