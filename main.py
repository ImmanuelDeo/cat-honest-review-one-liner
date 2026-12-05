#!/usr/bin/env python3
"""Write this entry's one line of cat review to /output/entry.txt.

Bounty: make.fun One Line Only: Your Cat's Honest Review of You
The line is at most 120 characters, so the sealed gate marks it Valid.
"""
import pathlib
import sys

ENTRY = (
    # One concrete feline detail does the work: the fridge is the only door
    # the cat can open, so the "eviction" from the warm laptop lands.
    "You close every door but the fridge. The laptop is my bed now. "
    "The 3am sprint across your face is not a mistake."
)


def write(dest: pathlib.Path, line: str) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(line, encoding="utf-8")
    return len(line)


def main() -> int:
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("/output/entry.txt")
    n = write(out, ENTRY)
    if not 1 <= n <= 120:
        raise SystemExit(f"entry is {n} chars, gate wants 1..120")
    print(f"wrote {n} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
