#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Session Has Expired: The One-Line Version That Hurts."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 199

ENTRY = (
    "For your security, sign in again\u2014we couldn't let everything you just wrote "
    "fall into your hands."
)


def validate_entry(text: str) -> str:
    """Validate that text satisfies the bounty's single-line UTF-8 gate (1-199 chars)."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string")
    if "\r" in text or "\n" in text or len(text.splitlines()) != 1:
        raise ValueError("Entry must be exactly one line with no line breaks")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only")
    if not (MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH):
        raise ValueError(
            f"Entry length must be {MIN_ENTRY_LENGTH}-{MAX_ENTRY_LENGTH} chars, got {len(text)}"
        )
    return text


def resolve_output_path(cli_output: str | None = None) -> Path:
    """Resolve the target output path from CLI argument, env var, or bounty default."""
    if cli_output:
        return Path(cli_output)
    env_output = os.environ.get("ENTRY_OUTPUT_PATH")
    if env_output:
        return Path(env_output)
    return DEFAULT_OUTPUT_PATH


def write_entry(output_path: Path = DEFAULT_OUTPUT_PATH, text: str = ENTRY) -> Path:
    """Create the parent directory if needed and write the validated entry as UTF-8."""
    validated = validate_entry(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{validated}\n", encoding="utf-8", newline="\n")
    return output_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the single-line expired-session entry to /output/entry.txt."
    )
    parser.add_argument(
        "-o",
        "--output",
        default=None,
        help="Override the output file path for local testing (default: /output/entry.txt).",
    )
    args = parser.parse_args(argv)
    write_entry(resolve_output_path(args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
