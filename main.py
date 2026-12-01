"""One-Line Language Roast: write a single roast line to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 160 characters, not only whitespace.
Our entry is 105 characters, one line, roasting TypeScript.
"""

import os

ENTRY = "TypeScript is JavaScript after it hired a lawyer: same chaos, but now every mistake comes with paperwork."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
