#!/usr/bin/env python3
"""
LALA - Automatic Instruction Update System

Converts natural language instructions into structured configuration updates.
Supports updating character settings, glossary entries, and global guidelines.
"""

import json
import sys
from pathlib import Path
import yaml


class InstructionRouter:
    """Routes natural language instructions to appropriate config updates."""

    def __init__(self, instructions_dir):
        self.instructions_dir = Path(instructions_dir)
        self.characters_file = self.instructions_dir / 'characters.json'
        self.glossary_file = self.instructions_dir / 'glossary.yaml'
        self.global_file = self.instructions_dir / 'global.txt'

    def process_instruction(self, instruction):
        """
        Process a natural language instruction and update configs.

        Args:
            instruction: Natural language instruction string
        """
        instruction_lower = instruction.lower()
        updates_made = []

        # Honorific level updates
        if '敬語' in instruction:
            result = self._update_honorific_level(instruction)
            if result:
                updates_made.append(result)

        # Emotion style updates
        if '感情' in instruction or '情感' in instruction:
            result = self._update_emotion_style(instruction)
            if result:
                updates_made.append(result)

        # Culture/glossary updates
        if '文化' in instruction or '用語' in instruction:
            result = self._update_culture_glossary(instruction)
            if result:
                updates_made.append(result)

        # Global guideline updates
        if 'トーン' in instruction or '全体' in instruction or 'スタイル' in instruction:
            result = self._update_global_guidelines(instruction)
            if result:
                updates_made.append(result)

        return updates_made

    def _update_honorific_level(self, instruction):
        """Update honorific levels in character settings."""
        # Determine target level
        if '控えめ' in instruction or 'カジュアル' in instruction or '砕け' in instruction:
            target_level = 'casual'
            level_name = 'カジュアル（控えめ）'
        elif '丁寧' in instruction or '敬語' in instruction:
            target_level = 'polite'
            level_name = '丁寧（敬語）'
        elif 'とても丁寧' in instruction or '最大' in instruction:
            target_level = 'very_polite'
            level_name = '非常に丁寧'
        else:
            target_level = 'polite'
            level_name = '丁寧（デフォルト）'

        # Update all characters
        if self.characters_file.exists():
            with open(self.characters_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            for character in data:
                character['honorific_level'] = target_level

            with open(self.characters_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            return f"敬語レベル → {level_name} (全キャラクター)"

        return None

    def _update_emotion_style(self, instruction):
        """Update emotion expression styles."""
        # Determine target style
        if '抑え' in instruction or '控え' in instruction or '淡々' in instruction:
            target_style = 'subtle'
            style_name = '控えめ'
        elif '豊か' in instruction or '表現' in instruction or '強調' in instruction:
            target_style = 'expressive'
            style_name = '豊か'
        elif '大げさ' in instruction or '過剰' in instruction:
            target_style = 'exaggerated'
            style_name = '大げさ'
        else:
            target_style = 'expressive'
            style_name = '豊か（デフォルト）'

        # Update all characters
        if self.characters_file.exists():
            with open(self.characters_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            for character in data:
                character['emotion_style'] = target_style

            with open(self.characters_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            return f"感情表現 → {style_name} (全キャラクター)"

        return None

    def _update_culture_glossary(self, instruction):
        """Update cultural term mappings in glossary."""
        updates = []

        # Load existing glossary
        if self.glossary_file.exists():
            with open(self.glossary_file, 'r', encoding='utf-8') as f:
                glossary = yaml.safe_load(f) or {}
        else:
            glossary = {}

        # Common patterns
        if '自然' in instruction or '保持' in instruction:
            # Keep Japanese cultural terms
            glossary['senpai'] = '先輩'
            glossary['kouhai'] = '後輩'
            glossary['sensei'] = '先生'
            updates.append("日本文化用語 → 日本語のまま保持")

        if '英訳' in instruction or '英語' in instruction:
            # Translate to English equivalents
            glossary['senpai'] = 'senior'
            glossary['kouhai'] = 'junior'
            glossary['sensei'] = 'teacher'
            updates.append("日本文化用語 → 英語に翻訳")

        # Save glossary
        if updates:
            with open(self.glossary_file, 'w', encoding='utf-8') as f:
                yaml.dump(glossary, f, allow_unicode=True, default_flow_style=False)

        return ', '.join(updates) if updates else None

    def _update_global_guidelines(self, instruction):
        """Update global translation guidelines."""
        # Append to global guidelines
        with open(self.global_file, 'a', encoding='utf-8') as f:
            f.write(f"\n# Updated: {instruction}\n")

        return f"グローバルガイドライン更新: {instruction[:30]}..."


def main():
    """Main entry point."""
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    instructions_dir = project_root / 'instructions'

    # Ensure instructions directory exists
    instructions_dir.mkdir(exist_ok=True)

    # Get instruction from stdin or command line
    if len(sys.argv) > 1:
        instruction = ' '.join(sys.argv[1:])
    else:
        print("📝 Enter instruction (natural language):")
        instruction = sys.stdin.read().strip()

    if not instruction:
        print("⚠️  No instruction provided")
        sys.exit(1)

    print(f"\n🤖 Processing instruction: {instruction}")
    print("=" * 60)

    # Process instruction
    router = InstructionRouter(instructions_dir)
    updates = router.process_instruction(instruction)

    if updates:
        print("\n✅ Updates applied:")
        for update in updates:
            print(f"   ✓ {update}")
        print(f"\n💾 Configuration files updated in: {instructions_dir}")
        print("   Next step: Run ADK orchestrator to regenerate translations")
    else:
        print("\n⚠️  No matching patterns found in instruction")
        print("   Supported keywords: 敬語, 感情, 文化, トーン, スタイル")


if __name__ == '__main__':
    main()
