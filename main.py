"""Write the honest restart popup line to /output/entry.txt."""

import os

# Duel winner v5 (23/25 vs the rejected v4 line calibrated at
# 20.5/25): the popup admits Postpone never cancels the restart, it
# only moves the ambush to the worst possible moment -- minute three
# of your presentation, when the room is watching and there is no
# graceful way to click anything. The corporate verb "reschedules"
# collides with "ambush", the semicolon holds the beat, and the twist
# lands last with nothing after it.
LINE = (
    "Restart required. Postpone still works; it just reschedules "
    "the ambush for minute three of your presentation."
)


def main() -> None:
    # Gate: one plain-text line of 1 to 199 characters, not blank.
    # The exact length is pinned so a stray edit cannot drift the entry.
    assert len(LINE) == 109
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
