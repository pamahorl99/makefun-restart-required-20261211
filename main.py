"""Restart Required to Update: The Honest One-Line Popup.

Writes the brutally honest restart-to-update popup, as one line of at
most 199 characters, to <MAKEFUN_OUTPUT_DIR>/entry.txt and prints it.
"""

import os

LINE = (
    "Restart required to install updates. Honestly, we waited until you "
    "had 47 tabs open, an unsaved document, and a call in 2 minutes. "
    "The update moves one icon 3 pixels. [Restart now] [In 4 min]"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
