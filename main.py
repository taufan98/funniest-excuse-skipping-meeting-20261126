"""The Funniest Excuse for Skipping a Meeting.

Writes one razor-sharp, single-line excuse (<= 200 characters) to
/output/entry.txt, for make.fun's
"The Funniest Excuse for Skipping a Meeting" bounty.

The line: the calendar auto-declining on your behalf is a fresh,
surprising turn on the classic "this could have been an email" —
relatable to anyone who has sat through a pointless meeting, and
tight enough to land in one breath.
"""

import os

EXCUSE = (
    "Sorry \u2014 my calendar auto-declined this meeting on my behalf. "
    "Even the software knows it could've been an email."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    assert EXCUSE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
