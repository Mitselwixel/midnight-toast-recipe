#!/usr/bin/env python3
"""Midnight Honey-Chilli Crunch Toast — make.fun entry program.

Writes one toast recipe (one slice of bread, four pantry ingredients)
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output), then self-checks
the output on every run: valid UTF-8, 1-600 characters, not only
whitespace, no trailing whitespace, round-trip byte-identical.
Exits non-zero if any check fails.
"""

import os
import sys

RECIPE = (
    "Midnight Honey-Chilli Crunch Toast\n"
    "\n"
    "Toast one thick slice of white bread until golden and crackling at "
    "the edges. Spread 1 tablespoon of salted butter over the hot slice "
    "so it melts deep into the crumb. Drizzle 1 teaspoon of runny honey "
    "in slow ribbons, scatter a pinch of chilli flakes for a warm hum of "
    "heat, then finish with a pinch of flaky sea salt. Sweet, salty, "
    "buttery crunch \u2014 ready in five minutes, no skill needed."
)


def fail(message):
    print("error: %s" % message, file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = RECIPE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)

    # Self-check on every run.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw != data:
        fail("entry.txt is not byte-identical to the recipe text")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        fail("entry.txt is not valid UTF-8")
    if text != RECIPE:
        fail("entry.txt does not match the recipe text exactly")
    if not (1 <= len(text) <= 600):
        fail("entry.txt is %d characters, must be 1-600" % len(text))
    if not text.strip():
        fail("entry.txt is only whitespace")
    for line in text.split("\n"):
        if line != line.rstrip():
            fail("entry.txt has trailing whitespace")

    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
