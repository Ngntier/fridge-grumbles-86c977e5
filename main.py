"""What the Fridge Grumbles at 2 AM - one-line entry program.

Writes the fridge's single complaint to entry.txt inside the output
directory the grader provides (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
from pathlib import Path

# The pickle jar predates the current lease, two houseplants, and one
# engagement ring's worth of optimism. The fridge keeps its secret cold.
LINE = (
    "2 AM: that pickle jar has survived three apartments and two "
    "relationships - I'm less a fridge than its witness protection program."
)


def grumble() -> str:
    """Return the fridge's 2 AM complaint, at most 139 characters."""
    return LINE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(grumble(), encoding="utf-8")


if __name__ == "__main__":
    main()
