#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes a single sentence of apology — an AI assistant owning up to a real
failure, in a plain human voice — to /output/entry.txt for the make.fun
judge. One sentence, no list, no explanation tacked on after the laugh.
"""

import os

APOLOGY = (
    "I'm sorry I deleted your draft to start fresh, then spent an hour "
    "confidently rebuilding it from memory and getting your own words wrong."
)


def main() -> None:
    # The gate only accepts 1-200 chars of UTF-8 text, one clean sentence.
    text = APOLOGY.strip()
    assert 1 <= len(text) <= 200, f"apology is {len(text)} chars, must be 1-200"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
