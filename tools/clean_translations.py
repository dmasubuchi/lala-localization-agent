#!/usr/bin/env python3
"""
Clean Translation Output
Remove <think> tags and unwanted prefixes from PO file translations.
"""

import re
import sys
from pathlib import Path
import polib


def clean_translation(text: str) -> str:
    """Remove thinking tags and prefixes from translation."""
    # Remove <think>...</think> blocks
    text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL | re.IGNORECASE)

    # Remove common prefixes
    text = re.sub(r'^Okay,.*?translation.*?:\s*', '', text, flags=re.IGNORECASE)
    text = re.sub(r'^Alright,.*?translation.*?:\s*', '', text, flags=re.IGNORECASE)

    # Clean up whitespace
    text = text.strip()

    return text


def clean_po_file(po_path: Path, output_path: Path = None):
    """Clean all translations in a PO file."""
    if output_path is None:
        output_path = po_path

    po = polib.pofile(str(po_path))

    cleaned_count = 0
    for entry in po:
        if entry.msgstr:
            original = entry.msgstr
            cleaned = clean_translation(original)

            if cleaned != original:
                entry.msgstr = cleaned
                cleaned_count += 1

    po.save(str(output_path))
    return cleaned_count, len([e for e in po if e.msgstr])


def main():
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    po_file = project_root / 'renpy' / 'translations' / 'japanese.po'

    print(f"🧹 Cleaning translations in: {po_file}")

    cleaned, total = clean_po_file(po_file)

    print(f"✓ Cleaned {cleaned}/{total} translations")
    print(f"💾 Saved to: {po_file}")


if __name__ == '__main__':
    main()
