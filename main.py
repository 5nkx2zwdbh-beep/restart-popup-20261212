#!/usr/bin/env python3
"""The honest restart-required popup nobody ships.

Forty unsaved tabs, a bug the user never noticed, and a
Remind Me Later button that only buys ten minutes before
the nagging resumes mid-sentence. One line, no mercy.
Standard library only, deterministic output.
Revised after gate check: the three painful anchors asserted.
"""

import os
from pathlib import Path

POPUP = (
    "Restart required to fix a bug you never noticed; your 40 "
    "unsaved tabs are coming with us. Click Remind Me Later and "
    "we will ask again mid-sentence."
)
CAP = 199


def inspect(text):
    if len(text) > CAP:
        raise ValueError(f"popup is {len(text)} chars, cap is {CAP}")
    if "\n" in text or text != text.strip():
        raise ValueError("a popup is one trimmed line")
    for anchor in ("Restart required", "40 unsaved tabs", "Remind Me Later"):
        if anchor not in text:
            raise ValueError(f"missing the painful detail: {anchor}")
    return text


def main():
    text = inspect(POPUP)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    print(f"popup shown ({len(text)} chars) at {destination}")


if __name__ == "__main__":
    main()
