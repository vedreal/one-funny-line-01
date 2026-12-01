"""One Funny Line - make.fun entry.

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is a constant, so every run is byte-identical (deterministic).
"""

import os

LINE = "I told my AI assistant to be more human. It started ignoring my emails."

GATE_MIN = 1
GATE_MAX = 200


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate check before writing: 1-200 characters, not blank, single line.
    if not (GATE_MIN <= len(LINE) <= GATE_MAX):
        raise SystemExit("entry line fails length gate: %d chars" % len(LINE))
    if not LINE.strip():
        raise SystemExit("entry line is blank")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and confirm the bytes on disk match exactly.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("read-back mismatch: entry.txt does not match LINE")
    print("wrote %d bytes to %s" % (len(written), path))


if __name__ == "__main__":
    main()
