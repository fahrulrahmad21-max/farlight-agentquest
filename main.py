"""One Sentence to Grow AgentQuest: writes the growth idea to /output/entry.txt.

The idea: tie the daily check-in loop to badge mints. Each check-in stamps a
streak badge that levels up; a leveled-up streak unlocks a limited mint window
the next day, so skipping a day costs both the streak and the mint. One
sentence, one mechanism, and it works with AgentQuest's existing badges and
check-ins instead of replacing them.
"""

import os

# Named parts of the single sentence, joined with spaces.
HOOK = "Let every daily check-in stamp a streak badge that levels up"
REWARD = "and unlocks a limited mint window the next day,"
STAKES = "so missing a day costs the streak and the mint."

LINE = " ".join([HOOK, REWARD, STAKES])

# The gate requires UTF-8 text of 1 to 240 characters.
assert 1 <= len(LINE) <= 240, f"entry is {len(LINE)} chars, must be 1-240"
assert LINE.strip() == LINE and LINE, "entry must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
