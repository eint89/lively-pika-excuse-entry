"""Write the entry text for the late-to-work excuse competition."""

import os

ENTRY = (
    "Alibi Alarm gives you a boss-ready excuse for being late in one tap, "
    "before panic sets in.\n"
    "- Pick traffic, toddler, train, or heroic-neighbor mode\n"
    "- Get one funny line plus a matching delay screenshot, timestamp, and route map\n"
    "- Tune believability from mild to courtroom, then save your favorites\n"
    "Try today's favorite: \"Sorry I'm late: my toddler hid my keys, then "
    "negotiated their release for three cookies and diplomatic immunity.\"\n"
    "Download Alibi Alarm and be late like you meant it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
