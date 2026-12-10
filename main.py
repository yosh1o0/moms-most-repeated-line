"""Entry for the mom's most repeated line bounty.

Running this module drops the entry line into a plain text file
inside the directory named by the ENTRY_OUTPUT_DIR variable.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "Turn that light off — I am not paying to light up the whole street, "
    "and if I have to come in there, you will wish you had listened "
    "the first three times."
)

FALLBACK_DIR = "/output"


def target_folder() -> Path:
    """Return the folder that should receive the entry file."""
    return Path(os.environ.get("ENTRY_OUTPUT_DIR", FALLBACK_DIR))


def deliver() -> Path:
    # Create the folder on demand, then write the single line.
    folder = target_folder()
    folder.mkdir(parents=True, exist_ok=True)
    entry_path = folder / "entry.txt"
    entry_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    return entry_path


if __name__ == "__main__":
    deliver()
