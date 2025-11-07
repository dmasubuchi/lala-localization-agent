#!/usr/bin/env python3
"""
Translation Quality Analysis
Generate statistics and quality metrics from PO file.
"""

import re
from pathlib import Path
from collections import Counter
import polib


def analyze_po_file(po_path: Path):
    """Analyze translation quality metrics."""
    po = polib.pofile(str(po_path))

    stats = {
        'total_entries': len(po),
        'translated': 0,
        'empty': 0,
        'with_think_tags': 0,
        'avg_length_original': 0,
        'avg_length_translation': 0,
        'character_counts': {},
        'samples': []
    }

    original_lengths = []
    translation_lengths = []

    for entry in po:
        if entry.msgstr:
            stats['translated'] += 1

            # Check for think tags
            if '<think>' in entry.msgstr.lower():
                stats['with_think_tags'] += 1

            # Length analysis
            original_lengths.append(len(entry.msgid))
            translation_lengths.append(len(entry.msgstr))

            # Collect samples
            if len(stats['samples']) < 10:
                stats['samples'].append({
                    'original': entry.msgid[:50],
                    'translation': entry.msgstr[:50],
                    'length_ratio': len(entry.msgstr) / max(len(entry.msgid), 1)
                })
        else:
            stats['empty'] += 1

    # Calculate averages
    if original_lengths:
        stats['avg_length_original'] = sum(original_lengths) / len(original_lengths)
        stats['avg_length_translation'] = sum(translation_lengths) / len(translation_lengths)

    return stats


def print_report(stats):
    """Print analysis report."""
    print("\n" + "="*60)
    print("📊 Translation Quality Analysis Report")
    print("="*60)

    print(f"\n## Summary")
    print(f"Total entries: {stats['total_entries']}")
    print(f"Translated: {stats['translated']} ({stats['translated']/stats['total_entries']*100:.1f}%)")
    print(f"Empty: {stats['empty']}")

    print(f"\n## Quality Issues")
    print(f"Entries with <think> tags: {stats['with_think_tags']} ({stats['with_think_tags']/max(stats['translated'],1)*100:.1f}%)")

    print(f"\n## Length Statistics")
    print(f"Avg original length: {stats['avg_length_original']:.1f} chars")
    print(f"Avg translation length: {stats['avg_length_translation']:.1f} chars")
    print(f"Expansion ratio: {stats['avg_length_translation']/max(stats['avg_length_original'],1):.2f}x")

    print(f"\n## Sample Translations")
    for i, sample in enumerate(stats['samples'][:5], 1):
        print(f"\n{i}. Original: {sample['original']}...")
        print(f"   Translation: {sample['translation']}...")
        print(f"   Ratio: {sample['length_ratio']:.2f}x")

    print("\n" + "="*60)


def main():
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    po_file = project_root / 'renpy' / 'translations' / 'japanese.po'

    print(f"📖 Analyzing: {po_file}")

    stats = analyze_po_file(po_file)
    print_report(stats)


if __name__ == '__main__':
    main()
