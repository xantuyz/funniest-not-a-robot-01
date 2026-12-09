"""Funniest "I'm Not a Robot" Proof Wins — entry writer.

Writes the one-line proof, exactly as bytes, to <output_dir>/entry.txt
with no trailing newline. The line is 8 words / 36 characters of pure
ASCII, a single sentence: a human proof that no checkbox could ever
capture — sucking in your stomach for an X-ray.

Before writing, the line is validated against the competition limits:
1–250 characters, at most 25 words, single line, pure ASCII, no
trailing newline. If any check fails the program exits non-zero and
writes nothing.

Output directory: sys.argv[1] if given, else the MAKEFUN_OUTPUT_DIR
environment variable, else /output. The file is created with mode 0644
regardless of the caller's umask (os.open + os.fchmod).
"""

import os
import sys

LINE = "I sucked in my stomach for my X-ray."


def validate(line: str) -> bytes:
    """Encode the entry line, enforcing the competition limits first."""
    if not (1 <= len(line) <= 250):
        raise SystemExit(f"entry must be 1-250 chars, got {len(line)}")
    words = line.split()
    if len(words) > 25:
        raise SystemExit(f"entry must be at most 25 words, got {len(words)}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    try:
        return line.encode("ascii")
    except UnicodeEncodeError:
        raise SystemExit("entry must be pure ASCII")


def main() -> int:
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    data = validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
