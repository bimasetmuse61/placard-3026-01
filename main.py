"""Placard from 3026: a single-sentence museum wall card (year 3026) explaining
one ordinary 2026 household object to future archaeologists.

Writes the wall card to /output/entry.txt. Fully deterministic: the same
single sentence is written on every run, using only the standard library.
"""

import os

ENTRY = (
    "Rice cooker, 2026: a lidded electric pot with one button, a keep-warm "
    "light, and a plastic measuring cup, which boiled rice until the water "
    "was gone, clicked itself off, and sat glowing on the counter "
    "for hours until someone remembered dinner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
