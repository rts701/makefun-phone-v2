#!/usr/bin/env python3
"""make.fun entry: the exact moment a phone at 1% gives up.

The program carries one line — an hour of heroic 1%, undone the
instant the bank texts a login code — from this file to entry.txt,
where the harness reads it.
"""
import os
from pathlib import Path

# The line: 1% is never really 1%. It lasts exactly as long as nothing
# matters, then dies at the one moment you actually need the screen.
LINE = "My phone sat at 1% for an hour, then died the instant the bank texted my login code — six digits I'll never see."


def file_line(text, folder):
    """Save the line as folder/entry.txt with mode 0644."""
    # The bounty gate: one line, 1-140 characters, nothing but the line.
    assert 1 <= len(text) <= 140, "line must be 1-140 characters"
    assert text.strip(), "line must not be whitespace only"
    assert "\n" not in text, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at /output; without it, the
    # line still lands in /output/entry.txt when run by hand.
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    file_line(LINE, out_folder)


if __name__ == "__main__":
    main()
