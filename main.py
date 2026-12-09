"""Write the Friday 5 PM hotfix one-liner to /output/entry.txt.

The program is deterministic and self-contained: it uses only the Python
standard library, needs no network access and reads no input files. The
output is exactly one git commit line, written as UTF-8 with no trailing
newline, so the file bytes match the approved entry text byte for byte.
"""

import os

LINE = "hotfix: stop Friday 5pm deploy from deleting prod cache (TTL was 0, not 3600)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
