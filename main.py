#!/usr/bin/env python3
"""Testimony of the fridge light, 3 a.m.

Required elements, checked off one by one:
  - the leftover: Maya's last dumpling;
  - the excuse, whispered: "quality control";
  - the breakfast scapegoat: the cat, who was asleep.
The light saw everything and has agreed to the cover story.
"""

import os

TESTIMONY = (
    "3 a.m., my light on your face: you ate Maya's last dumpling "
    "whispering 'quality control' \u2014 at breakfast, we blame the cat."
)


def emit(line: str) -> None:
    # Leftover, excuse and scapegoat must all survive the cap.
    assert len(line) <= 160, "the gate caps this at 160 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    emit(TESTIMONY)
