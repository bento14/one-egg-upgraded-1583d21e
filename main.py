"""One Egg, One Seriously Upgraded Breakfast — entry writer.

Writes the single plain-text entry line to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable
(local verification runs).
"""

import os

ENTRY = (
    "Fry one egg in 1 tablespoon of chili crisp for 90 seconds, "
    "until the edges turn lacy-crisp but the yolk stays molten; "
    "break it open so chili oil and yolk sauce every bite."
)


def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
