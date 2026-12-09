#!/usr/bin/env python3
"""Entry generator for 'The Funniest Thing Your Phone Would Say'."""

import argparse
import os
from pathlib import Path

DEFAULT_OUTPUT = Path("/output/entry.txt")

LINE = (
    "My screen is cracked, I'm down to 4%, "
    "and you've got me refreshing the tracking page for my own replacement."
)


def validate_line(text: str) -> str:
    """Verify the output satisfies the competition gate rules."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace only.")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single trimmed line.")
    if len(text) > 200:
        raise ValueError(f"Entry text exceeds 200 characters ({len(text)}).")
    return text


def write_entry(output_path: Path, text: str) -> None:
    """Write the entry as world-readable UTF-8 text."""
    os.umask(0o022)
    output_path.parent.mkdir(parents=True, mode=0o755, exist_ok=True)
    data = validate_line(text).encode("utf-8")
    output_path.write_bytes(data)
    os.chmod(output_path, 0o644)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the phone comedy line to /output/entry.txt."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Destination path (defaults to /output/entry.txt).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    write_entry(args.output, LINE)


if __name__ == "__main__":
    main()
