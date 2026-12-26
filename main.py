#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe entry."""

import os
from pathlib import Path

RECIPE = (
    "Spread mayonnaise over outsides of two \u00bd-inch sourdough slices, "
    "fill with 2 oz sharp cheddar and 1 oz Gruy\u00e8re, cover in a dry "
    "skillet on low 4 minutes a side\u2014the lid steams it molten\u2014rest 1 minute."
)


def validate(text: str) -> str:
    """Return text unchanged when it satisfies the one-line gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"recipe must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("recipe must be a single line")
    if not text.strip():
        raise ValueError("recipe must not be blank")
    if not text.endswith("."):
        raise ValueError("recipe must be one complete sentence")
    return text


def main() -> None:
    text = validate(RECIPE)
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
