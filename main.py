"""Your Wallet the Day After Payday: One Honest Line — make.fun entry.

Pure Python standard library. Writes one line, spoken by the wallet
itself, to /output/entry.txt. Deterministic: the same line on every
run, no randomness, no network, no input files.

The line (176 characters, gate is 1-200) was picked from the
candidates in DRAFTS.md: the Friday-to-Monday collapse in one arc,
three exact amounts that emptied it (rent, a "quick" Costco run, the
dinner bill grabbed to look rich), and the wallet reduced to begging
for bus fare.
"""

import os

LINE = (
    "Friday you stuffed me with $2,847 and called us rich; Monday I'm "
    "begging for bus fare—$1,150 rent, a $214 'quick' Costco run, and "
    "the $137 dinner bill you grabbed to look rich."
)


def check_line(line: str) -> None:
    """Guard the brief's hard limits before anything is written.

    One line of 1-200 characters of UTF-8 text, not only whitespace —
    if a future edit breaks the gate, fail loudly instead of silently
    entering an ineligible line.
    """
    assert line == line.strip(), "must have no leading/trailing space"
    assert not any(c in line for c in "\n\r\t"), "must be one line"
    assert 1 <= len(line) <= 200, "must fit the 1-200 character gate"
    assert line.strip(), "must not be only whitespace"
    assert "$" in line, "brief: name the exact amount that emptied it"


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
