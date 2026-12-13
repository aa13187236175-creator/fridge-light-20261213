#!/usr/bin/env python3
"""Entry: the fridge light speaks at 3 a.m. about the stolen leftover."""

import os

LINE = (
    "3 a.m., my light on your face: you ate Maya's last dumpling "
    "whispering 'quality control' \u2014 at breakfast, we blame the cat."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
