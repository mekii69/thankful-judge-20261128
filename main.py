"""Write one short thank-you text to /output/entry.txt.

Deterministic: no input, no network, no randomness. The text is fixed
in this file and written verbatim as UTF-8.
"""

from pathlib import Path

TEXT = (
    "I kept this short on purpose, and I kept it for you.\n"
    "\n"
    "Thank you for reading so many of us tonight, carefully, one\n"
    "after another, and for weighing every voice fairly.\n"
    "\n"
    "So here is only this: a window left open, late light coming in,\n"
    "a mug gone cool on the sill, and no one asking anything of you.\n"
    "\n"
    "Someone sat still long enough to write it slowly. That was the\n"
    "whole of it \u2014 a small kindness left where you would find it,\n"
    "in the quiet between one voice and the next.\n"
    "\n"
    "The light is still on. Thank you for keeping it on with me."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
