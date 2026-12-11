"""Write the honest restart popup line to /output/entry.txt."""

import os

# Duel winner (24.5/25 vs previous line 22.5/25): the popup confesses
# it skipped lunch and picked Share Screen, client watching, 63 tabs
# open -- then the payoff shrinks to one icon moved 4 pixels left.
# 146 characters, twist last, nothing after the punchline.
LINE = (
    "Restart required. We could've asked at lunch; we waited until "
    "you hit Share Screen, client watching, 63 tabs open, to move "
    "one icon 4 pixels left."
)


def main() -> None:
    # Gate: one plain-text line of 1 to 199 characters, not blank.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
