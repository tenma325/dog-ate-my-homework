#!/usr/bin/env python3
"""Entry for make.fun: The Dog Ate My Homework, Funniest Excuse.

The entry is a single line, under 200 characters, in which a
dog explains why the homework got eaten. The dog's defence
is academic rigour: the homework said, in clear instructions,
to show your work, and the dog merely complied in the most
direct way available to a dog. Digestion, the dog notes, is
the only peer review that homework was ever going to pass,
and unlike the teacher, the dog actually read every page,
twice, because the essay was apparently worth savouring.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I ate the homework because it said 'show your work,' and "
    "frankly, my digestion is the only peer review it was ever "
    "going to pass."
)

# The dog has reviewed twelve assignments this semester and
# regrets none of them; the maths ones were seasoned best.
PAGES_REVIEWED = 12


def render_entry() -> str:
    """Return the excuse exactly as the dog delivered it."""
    return ENTRY_TEXT


def one_line_dog_excuse(text: str) -> bool:
    """Confirm the excuse is a single line under 200 characters."""
    return "\n" not in text and len(text) < 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_dog_excuse(text), "the dog stays under the cap"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
