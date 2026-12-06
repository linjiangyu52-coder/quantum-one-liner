#!/usr/bin/env python3
"""Quantum One-Liner Sprint: a program that writes one funny line.

The line is spoken by a quantum computer, in the first person. It turns
imposter syndrome into superposition: the machine is both the expert and
the fraud until someone asks it a question -- and being observed is what
collapses it into one or the other.

The program is deterministic (standard library only, no network, no
randomness) and writes exactly one line of at most 280 characters to
/output/entry.txt, with no trailing newline.
"""

import os

LINE = (
    "I don't have imposter syndrome, I have superposition syndrome: "
    "I'm both the expert and the fraud until someone asks me a question."
)

# Words that keep the joke on the competition's subject: something a
# quantum computer would say, about superposition, entanglement or
# Schroedinger's cat. The program refuses to emit an off-topic line.
THEME_WORDS = ("superposition", "entanglement", "quantum", "qubit", "cat")


def validate(line):
    """Check the entry against the competition's gate before writing it."""
    line = line.strip()
    if not line:
        raise ValueError("the entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be exactly one line")
    if not 1 <= len(line) <= 280:
        raise ValueError("the entry must be 1 to 280 characters")
    lowered = line.lower()
    if not any(word in lowered for word in THEME_WORDS):
        raise ValueError("the entry must be about quantum physics")
    return line


def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print("characters: %d" % len(line))


if __name__ == "__main__":
    main()
