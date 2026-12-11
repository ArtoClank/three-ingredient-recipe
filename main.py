#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one recipe line to /output/entry.txt and prints it. Deterministic:
the same line every run, no network, no input. The line is 155 characters,
within the 1-160 character cap, valid UTF-8, non-whitespace.

The recipe in one breath: three cheap, ordinary ingredients (chicken
thighs, garlic, lemon) and one exact trick — a cold pan and twelve
untouched minutes render the fat slowly, so the skin crisps glassy
instead of steaming; smashed garlic basted in that fat perfumes the
meat, and lemon squeezed over at the end cuts the richness the way a
restaurant finish does.
"""

import os

LINE = "Chicken thighs, garlic, lemon: start skin-down in a cold pan, untouched 12 minutes till skin shatters; flip, baste with smashed garlic, squeeze lemon over."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
