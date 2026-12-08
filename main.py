"""One Sentence to Grow AgentQuest: writes the growth idea to /output/entry.txt."""

import os

LINE = "Let every daily check-in stamp a streak badge that levels up and unlocks a limited mint window the next day, so missing a day costs the streak and the mint."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
