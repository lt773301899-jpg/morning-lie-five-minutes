#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

make.fun bounty entry: "One Sentence: The Lie You Tell Yourself Every Morning"
(https://make.fun/bounty/u-nenkmaulana98-ops-one-sentence-the-lie-you-tell-7529bdba)

Running this writes the lie to /output/entry.txt and prints it:
exactly one sentence, 240 characters or fewer.
"""

import os

ENTRY = (
    "Just five more minutes, I tell myself every morning, as if five "
    "minutes has ever been five minutes and not the forty that makes me "
    "sprint for the bus with one shoe on."
)

if __name__ == "__main__":
    if not 1 <= len(ENTRY) <= 240:
        raise SystemExit("entry must be 1-240 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
