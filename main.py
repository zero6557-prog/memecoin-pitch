"""One-Line Memecoin Pitch entry.

Writes the VOICEMAIL pitch to /output/entry.txt.
"""

import os

LINE = (
    "VOICEMAIL is a memecoin you can only buy by leaving a message "
    "after the beep, and the team returns your call within three to "
    "five business days."
)


def validate_line(line):
    """Check the entry against the gate: 1-160 chars, one line."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Re-read verification: what was written must match LINE exactly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("re-read mismatch: entry.txt does not match LINE")
    validate_line(written)
    print("Wrote %s: %d chars, valid." % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
