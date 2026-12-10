#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — entry program.

Writes exactly one line (110 characters) to /output/entry.txt.
No network, no arguments, deterministic.
"""
import os

LINE = (
    "Your session has expired. Please log in again. "
    "Your unsaved work has left the chat, and it is not coming back."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry must be 1-199 characters")
    try:
        out_dir = "/output"
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
