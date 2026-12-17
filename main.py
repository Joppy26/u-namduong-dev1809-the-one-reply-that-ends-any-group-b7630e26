# SPDX-License-Identifier: MIT
"""Write the competition entry to /output/entry.txt."""

import os

ENTRY = (
    "Ruling from the mute-button majority: argument adjourned until "
    "everyone admits they joined halfway, read nothing, and are currently "
    "fighting a screenshot. Snacks are served."
)


def main() -> None:
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
