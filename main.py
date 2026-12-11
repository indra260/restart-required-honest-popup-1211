"""Write the honest restart popup line to /output/entry.txt."""

import os

# Duel winner (v2, 23.5/25 vs incumbent 22.0): the trade is stated
# plainly -- one invisible bug fixed, one nearly finished render
# destroyed 41 seconds from done. 128 characters, twist last.
LINE = (
    "Restart required. The update fixes 1 bug you'll never notice and "
    "will cost you the 38-minute render that finishes in 41 seconds."
)


def main() -> None:
    # Gate: one plain-text line of 1 to 199 characters.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
