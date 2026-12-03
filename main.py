"""Wallet horoscope for next week.

Writes a single horoscope line for a crypto wallet to
/output/entry.txt (UTF-8, one line, at most 20 words).
Deterministic: every run writes exactly the same bytes.
"""

import os
import sys

HOROSCOPE = (
    "Next week you'll find $0.03 in a forgotten wallet, "
    "feel rich for eleven seconds, then pay $1.80 to move it."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_WORDS = 20
MAX_CHARS = 140


def resolve_output_path(argv):
    """Return the output path: argv override, env override, else default."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)


def validate_text(text):
    """Validate the horoscope against the competition gate.

    The gate requires UTF-8 text of 1 to 140 characters, not only
    whitespace, and the task caps the line at 20 words.
    """
    if not text or not text.strip():
        raise ValueError("horoscope text must not be empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError("horoscope text exceeds 140 characters")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("horoscope text exceeds 20 words")
    if "\n" in text or "\r" in text:
        raise ValueError("horoscope text must be a single line")
    return text


def write_entry(text, output_path):
    """Validate the text, then write it to output_path as UTF-8."""
    validated = validate_text(text)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validated)


def main(argv=None):
    """Write the horoscope line to the output path.

    The output path comes from the first argument, else the
    ENTRY_OUTPUT environment variable, else /output/entry.txt.
    """
    if argv is None:
        argv = sys.argv
    output_path = resolve_output_path(argv)
    write_entry(HOROSCOPE, output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
