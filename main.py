#!/usr/bin/env python3
"""make.fun entry: one-line recipe for the perfect bowl of ramen.

Writes the one-line recipe (192 chars) to /output/entry.txt,
falling back to ./output/entry.txt on permission error.
"""

import os

TEXT = "Boil 1 egg for 7 minutes; simmer 2 cups broth; add a ramen noodle block and cook 3 minutes; stir in 1 tsp soy sauce, then top with the peeled egg, scallions, and a bright-red chili-oil spiral."

PATHS = ["/output/entry.txt", "./output/entry.txt"]


def self_check(text: str) -> None:
    """Self-checks: UTF-8 byte length in 1-200, and single line (no newlines)."""
    n = len(text.encode("utf-8"))
    if not (1 <= n <= 200):
        raise ValueError(f"UTF-8 length self-check failed: {n} bytes (expected 1-200)")
    if "\n" in text or "\r" in text:
        raise ValueError("single-line self-check failed: recipe contains newline characters")
    print(f"self-check ok: {n} bytes UTF-8 (range 1-200), single line")


def write_entry(text: str) -> str:
    """Write text with no trailing newline. Returns the path written."""
    last_err = None
    for i, path in enumerate(PATHS):
        try:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            return path
        except PermissionError as e:
            last_err = e
            if i + 1 < len(PATHS):
                fallback = PATHS[i + 1]
                os.makedirs(os.path.dirname(fallback) or ".", exist_ok=True)
                print(f"permission error on {path} ({e}); falling back to {fallback}")
    raise last_err


def main() -> None:
    self_check(TEXT)
    path = write_entry(TEXT)
    with open(path, "rb") as f:
        data = f.read()
    assert data == TEXT.encode("utf-8"), f"verification failed: {len(data)} bytes on disk"
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
