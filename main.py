#!/usr/bin/env python3
"""Write the one-line late excuse to the grader output folder."""

import os


def load_line():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as handle:
        line = handle.read().strip()
    if not line or "\n" in line:
        raise ValueError("entry.txt must hold exactly one non-empty line")
    return line


def main():
    line = load_line()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(output_path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
