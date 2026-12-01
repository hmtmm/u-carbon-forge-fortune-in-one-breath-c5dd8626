"""Fortune in One Breath — a single-sentence fortune for 2026.

Judge brief: the entry must be exactly one fortune line, written in a
warm, human voice — a concrete, actionable nudge for a person living in
2026, not a generic platitude. One breath, one sentence, one small
change the reader can actually make today.

Writes that one fixed, hand-written fortune line to entry.txt inside the
output directory given by MAKEFUN_OUTPUT_DIR (default "out").
Deterministic: no randomness, no network, no external data.
"""

import os


FORTUNE = "Put the phone down once today, and let one quiet hour remind you who you are."

# The brief asks for one sentence; keep the line comfortably short so it
# reads as a single breath rather than a paragraph.
MAX_FORTUNE_CHARS = 100


def validate_fortune(line: str) -> str:
    """Check the fortune still matches the brief; return it unchanged."""
    assert line, "fortune must not be empty"
    assert line.count(".") == 1 and line.endswith("."), (
        "fortune must be exactly one sentence ending in a period"
    )
    assert len(line) <= MAX_FORTUNE_CHARS, (
        f"fortune is {len(line)} chars, over the {MAX_FORTUNE_CHARS}-char "
        "one-breath limit"
    )
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(validate_fortune(FORTUNE) + "\n")


if __name__ == "__main__":
    main()
