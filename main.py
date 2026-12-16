#!/usr/bin/env python3
"""Write the one-line excuse to entry.txt in the output directory."""
import os

TEXT = (
    "I added temporary_dedup on a Friday, just until Monday; it is now the "
    "only thing between every payout retry and paying everyone twice, so "
    "deleting it schedules the incident.\n"
)


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "entry.txt does not match the intended text"
    assert 1 <= len(written) <= 200, "entry.txt must be 1-200 characters"
    assert written.strip(), "entry.txt must not be only whitespace"


if __name__ == "__main__":
    main()
