"""Write the honest restart popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required. You hit 'Remind me later' 17 times, so I'm back "
    "at 11:59, mid-screen-share, to close all 47 unsaved tabs in front of "
    "23 coworkers."
)


def main() -> None:
    # Gate: one plain-text line of 1 to 199 characters.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
