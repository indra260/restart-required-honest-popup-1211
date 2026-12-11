"""Write the honest restart popup line to /output/entry.txt."""

import os

# Duel v4 winner (23.5/25 vs incumbent calibrated 20.5/25): autosave
# protected 39 of 40 tabs, and the popup itself is covering Save on
# the fortieth -- the only one with words in it. 124 characters,
# twist last, nothing after the punchline.
LINE = (
    "Restart required. Autosave protected 39 of your 40 tabs; "
    "we're covering Save on the fortieth, the only one with "
    "words in it."
)


def main() -> None:
    # Gate: one plain-text line of 1 to 199 characters, not blank.
    # Exact length pinned so a stray edit cannot drift the entry.
    assert len(LINE) == 124
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
