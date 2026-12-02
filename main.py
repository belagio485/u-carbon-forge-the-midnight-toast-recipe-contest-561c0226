# SPDX-License-Identifier: MIT
"""Midnight Toast entry: writes one short toast recipe to entry.txt.

The grader runs this file as: python3 -P -s /bot/main.py
It must leave a UTF-8 text of 1 to 600 characters at
$MAKEFUN_OUTPUT_DIR/entry.txt and exit 0, identically on every run.
"""

from os import chmod, environ, makedirs
from os.path import join

TOAST_LINES = (
    "Midnight Crunch Toast",
    "",
    "1 thick slice of white bread",
    "2 tbsp peanut butter",
    "1/2 ripe banana, sliced into coins",
    "1 tsp honey",
    "6 plain potato chips",
    "",
    "Toast the bread until deep golden and crisp at the edges.",
    "Spread the peanut butter edge to edge while the toast is hot,",
    "so it melts glossy into every crackle.",
    "Lay the banana coins in one snug layer, drizzle the honey",
    "in a thin zigzag, then crush the chips over the top last,",
    "so they stay shattering-crisp.",
    "Eat at once: warm, salty-sweet, soft banana, loud crunch.",
    "Five minutes, toaster only, no pan to wash.",
)


def build_recipe_text():
    text = "\n".join(TOAST_LINES) + "\n"
    if not 1 <= len(text) <= 600:
        raise ValueError("recipe text must be 1 to 600 characters")
    if not text.strip():
        raise ValueError("recipe text must not be only whitespace")
    return text


def main():
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    makedirs(out_dir, exist_ok=True)
    target = join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_recipe_text())
    chmod(target, 0o644)


if __name__ == "__main__":
    main()
