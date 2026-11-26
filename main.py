"""Fortune Cookie Wisdom for Developers.

The line is written as a real fortune cookie: one short, balanced
sentence that lands in a single breath. It speaks to a truth of a
developer's day — cursing the legacy code someone else left behind —
and turns it with a quiet mirror: the code you ship tonight becomes
that same legacy, teaching the next developer the very same patience.
That cycle is the twist that rewards a second read.
"""

import os

TEXT = "The legacy code you curse will teach you patience; the code you ship tonight will teach it to someone else."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
