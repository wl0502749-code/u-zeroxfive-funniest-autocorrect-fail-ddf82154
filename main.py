"""Funniest Autocorrect Fail — make.fun entry.

Writes one original, single-line autocorrect fail (under 200 characters)
to /output/entry.txt, and prints it to stdout.
"""

import os

ENTRY = (
    "I texted my wife 'Can you pick up milk?' Autocorrect sent "
    "'Can you pick up Mike?' — now a stranger named Mike is at my door."
)


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"entry must be 1-199 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
