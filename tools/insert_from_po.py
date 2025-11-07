#!/usr/bin/env python3
"""
LALA - Insert translations from PO file back into Ren'Py script

This tool reads a PO file with translations and updates the corresponding
Ren'Py script files with translated text.
"""

import os
import re
import sys
from pathlib import Path
import polib


def load_translations(po_path):
    """
    Load translations from PO file into a dictionary.

    Returns:
        dict: Mapping of original text (msgid) to translation (msgstr)
    """
    po = polib.pofile(po_path)

    translations = {}
    for entry in po:
        if entry.msgstr:  # Only include non-empty translations
            translations[entry.msgid] = entry.msgstr

    return translations


def insert_translations_into_rpy(rpy_path, translations):
    """
    Update Ren'Py script with translations.

    Creates a new translation block with Japanese translations.
    """
    with open(rpy_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    output_lines = []
    translation_added = False

    # Check if translation block already exists
    has_translation_block = any('translate japanese' in line for line in lines)

    if has_translation_block:
        # Update existing translation block
        in_translation_block = False

        for line in lines:
            if 'translate japanese' in line:
                in_translation_block = True
                output_lines.append(line)
            elif in_translation_block and line.strip().startswith('"'):
                # This is a source string, check if we have translation
                match = re.search(r'"([^"]+)"', line)
                if match:
                    original = match.group(1)
                    if original in translations:
                        # Replace with translation
                        indent = len(line) - len(line.lstrip())
                        output_lines.append(' ' * indent + f'"{translations[original]}"\n')
                        continue
                output_lines.append(line)
            else:
                if in_translation_block and not line.strip():
                    in_translation_block = False
                output_lines.append(line)
    else:
        # Create new translation block at the end
        output_lines = lines

        if translations:
            output_lines.append('\n# Japanese translation\n')
            output_lines.append('translate japanese strings:\n')

            for original, translated in translations.items():
                output_lines.append(f'    old "{original}"\n')
                output_lines.append(f'    new "{translated}"\n')
                output_lines.append('\n')

            translation_added = True

    # Write back to file
    with open(rpy_path, 'w', encoding='utf-8') as f:
        f.writelines(output_lines)

    return len(translations) if translation_added else len([l for l in output_lines if 'new "' in l])


def main():
    """Main entry point for insertion."""
    # Determine project root
    script_dir = Path(__file__).parent
    project_root = script_dir.parent

    # Default paths
    po_file = project_root / 'renpy' / 'translations' / 'japanese.po'
    renpy_dir = project_root / 'renpy' / 'game'

    # Check if PO file exists
    if not po_file.exists():
        print(f"⚠️  PO file not found: {po_file}")
        print("Please run extract_to_po.py first")
        sys.exit(1)

    print(f"📖 Loading translations from {po_file.name}...")
    translations = load_translations(po_file)

    if not translations:
        print("⚠️  No translations found in PO file")
        print("Please add translations in Weblate or manually edit the PO file")
        sys.exit(1)

    print(f"📝 Found {len(translations)} translated strings")

    # Find all .rpy files
    rpy_files = list(renpy_dir.glob('**/*.rpy'))

    if not rpy_files:
        print(f"⚠️  No .rpy files found in {renpy_dir}")
        sys.exit(1)

    print(f"\n📝 Inserting translations into {len(rpy_files)} script(s)...")

    total_inserted = 0
    for rpy_file in rpy_files:
        count = insert_translations_into_rpy(rpy_file, translations)
        if count > 0:
            print(f"   ✓ {rpy_file.name}: {count} translations")
            total_inserted += count

    print(f"\n✅ Insertion complete!")
    print(f"   Total translations inserted: {total_inserted}")
    print(f"   Next step: Preview in Ren'Py (renpy renpy/game)")


if __name__ == '__main__':
    main()
