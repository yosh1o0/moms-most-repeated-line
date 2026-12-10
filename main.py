"""One-line entry: the sentence every mom repeats, word for word.

The joke: the electricity bill, the whole street lit up, and the
escalating threat that only lands because everyone has heard it a
thousand times — specific enough that the whole family hears her
voice. Gate check: the line is 153 characters, inside the kit's
1-to-200 character gate, written plus one trailing newline to
ENTRY_OUTPUT_DIR/entry.txt (default /output/entry.txt). No input,
no network, deterministic."""

from os import environ
from pathlib import Path

LINE = 'Turn that light off — I am not paying to light up the whole street, and if I have to come in there, you will wish you had listened the first three times.'


def write_entry() -> Path:
    """Write LINE plus exactly one trailing newline; return the path."""
    out_dir = Path(environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
