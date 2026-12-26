"""Write the houseplant's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I didn't die of thirst; I died of your neighbour's confidence — "
    "she watered me twice, moved me into direct sun, and said you'd "
    "'never notice,' so I made sure you would."
)
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS or "\n" in ENTRY:
        raise ValueError(f"entry must be one line of 1-{MAX_CHARS} characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
