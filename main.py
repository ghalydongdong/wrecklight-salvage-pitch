#!/usr/bin/env python3
"""Entry for make.fun's "The Hundred Play Pitch Jam" bounty.

Writes one original game pitch in exactly four lines (Name, Hook, Core loop,
Why replay) to /output/entry.txt. Gate: 1-800 characters / max 120 words,
UTF-8, not only whitespace.
"""

import os

ENTRY = (
    "Name: Wrecklight Salvage\n"
    "Hook: You are the last diver in a drowned city, and every wreck you strip "
    "keeps your airship - and your crew - alive one more night.\n"
    "Core loop: In the first 30 seconds you dive, pry one glowing panel off a "
    "sinking tram, dodge a patrol eel, and surface before your air gauge hits red.\n"
    "Why replay: Each dive reshuffles the wreck layout, the eel patrols, and "
    "which crew member begs you to save their keepsake instead of the fuel - "
    "so no two nights cost you the same thing."
)


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
