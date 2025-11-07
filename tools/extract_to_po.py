#!/usr/bin/env python3
"""
LALA - Extract translatable strings from Ren'Py script to PO file

This tool parses .rpy files and extracts all translatable strings into
a gettext PO file format for use with Weblate.
"""

import os
import re
import sys
from pathlib import Path
import polib


def extract_strings_from_rpy(rpy_path):
    """
    Extract translatable strings from a Ren'Py script file.

    Looks for strings in dialogue, menus, and translation blocks.
    Returns a list of unique translatable strings.
    """
    strings = []

    with open(rpy_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pattern 1: Direct dialogue strings (quoted strings not in comments)
    # Matches: "Hello, world!"
    dialogue_pattern = r'^\s*"([^"]+)"'

    # Pattern 2: Character dialogue
    # Matches: character "dialogue text"
    char_dialogue_pattern = r'^\s*\w+\s+"([^"]+)"'

    # Pattern 3: Menu options
    # Matches: "menu option":
    menu_pattern = r'^\s*"([^"]+)"\s*:'

    # Pattern 4: Translation blocks
    # Matches: old "original" / new "translation"
    translate_pattern = r'^\s*(?:old|new)\s+"([^"]+)"'

    for line in content.split('\n'):
        # Skip comments
        if line.strip().startswith('#'):
            continue

        # Try all patterns
        for pattern in [dialogue_pattern, char_dialogue_pattern, menu_pattern, translate_pattern]:
            match = re.search(pattern, line)
            if match:
                text = match.group(1)
                # Skip very short strings and variables
                if len(text) > 1 and not text.startswith('{') and not text.startswith('['):
                    strings.append(text)
                break

    return list(set(strings))  # Remove duplicates


def create_po_file(strings, output_path, language='ja'):
    """
    Create a PO file from extracted strings.

    Args:
        strings: List of translatable strings
        output_path: Path to output PO file
        language: Target language code (default: 'ja')
    """
    po = polib.POFile()

    # Set metadata
    po.metadata = {
        'Project-Id-Version': 'LALA Ren\'Py Translation',
        'Report-Msgid-Bugs-To': 'admin@localhost',
        'POT-Creation-Date': '2025-10-31 00:00+0000',
        'PO-Revision-Date': '2025-10-31 00:00+0000',
        'Last-Translator': 'LALA System <noreply@localhost>',
        'Language-Team': 'Japanese',
        'Language': language,
        'MIME-Version': '1.0',
        'Content-Type': 'text/plain; charset=UTF-8',
        'Content-Transfer-Encoding': '8bit',
    }

    # Add entries
    for string in sorted(strings):
        entry = polib.POEntry(
            msgid=string,
            msgstr='',  # Empty translation initially
        )
        po.append(entry)

    # Save PO file
    po.save(output_path)
    print(f"✓ Created PO file with {len(strings)} strings: {output_path}")


def main():
    """Main entry point for extraction."""
    # Determine project root (parent of tools/ directory)
    script_dir = Path(__file__).parent
    project_root = script_dir.parent

    # Default paths
    renpy_dir = project_root / 'renpy' / 'game'
    output_dir = project_root / 'renpy' / 'translations'
    output_file = output_dir / 'japanese.po'

    # Create output directory if needed
    output_dir.mkdir(parents=True, exist_ok=True)

    # Find all .rpy files
    rpy_files = list(renpy_dir.glob('**/*.rpy'))

    if not rpy_files:
        print(f"⚠️  No .rpy files found in {renpy_dir}")
        print("Please create a Ren'Py script first (e.g., renpy/game/script.rpy)")
        sys.exit(1)

    print(f"📖 Scanning {len(rpy_files)} Ren'Py script(s)...")

    # Extract strings from all files
    all_strings = []
    for rpy_file in rpy_files:
        print(f"   - {rpy_file.name}")
        strings = extract_strings_from_rpy(rpy_file)
        all_strings.extend(strings)

    # Remove duplicates
    unique_strings = list(set(all_strings))
    print(f"📝 Found {len(unique_strings)} unique translatable strings")

    # Create PO file
    create_po_file(unique_strings, output_file)

    print("\n✅ Extraction complete!")
    print(f"   Next step: Review translations in Weblate (http://localhost:8080)")


if __name__ == '__main__':
    main()
