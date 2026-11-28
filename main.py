"""One Word From Your Ex — entry program.

Writes exactly one word, the word my ex would use to describe me,
to /output/entry.txt. Pure standard library, no network, no input data.
"""

import os

ENTRY_WORD = "Blocked"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_WORD)



if __name__ == "__main__":
    main()
