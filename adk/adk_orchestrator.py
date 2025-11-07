#!/usr/bin/env python3
"""
LALA - ADK Orchestrator with 4-Agent System

Coordinates 4 specialized LLM agents using Google ADK's ParallelWorkflow:
1. HonorificAgent - Japanese honorific/politeness levels
2. EmotionAgent - Emotional tone and expression
3. CultureAgent - Cultural localization decisions
4. QAAgent - Quality assurance checks

Each agent runs in parallel using local Ollama models.
"""

import json
import sys
from pathlib import Path
from typing import Dict, List

# Note: Google ADK and ollama imports
# These will be available after: pip install -r requirements.txt
try:
    import ollama
    # from google.adk.agents import BaseAgent, ParallelWorkflow, CustomTool
    # Placeholder for development - uncomment when ADK is installed
except ImportError as e:
    print(f"⚠️  Required packages not installed: {e}")
    print("Please run: pip install -r requirements.txt")
    sys.exit(1)

import polib


class WeblateToolSimulator:
    """
    Simulates Weblate API integration as a CustomTool.
    In production, this would use Weblate's REST API.
    """

    def __init__(self, po_file_path):
        self.po_file_path = po_file_path
        self.po = polib.pofile(po_file_path)

    def update_translation(self, msgid: str, msgstr: str, comment: str = ""):
        """Update a translation entry in the PO file."""
        entry = self.po.find(msgid)
        if entry:
            entry.msgstr = msgstr
            if comment:
                entry.comment = comment
            return True
        return False

    def save(self):
        """Save changes to PO file."""
        self.po.save(self.po_file_path)


class HonorificAgent:
    """
    Agent specializing in Japanese honorific and politeness levels.
    Uses qwen3:8b model optimized for Japanese language.
    """

    def __init__(self, config: Dict, weblate_tool):
        self.name = "HonorificAgent"
        self.model = "qwen3:8b"  # Japanese language specialist
        self.config = config
        self.weblate = weblate_tool

    def process(self, msgid: str, max_retries: int = 3) -> str:
        """Process a string and generate appropriate honorific-aware translation."""
        prompt = f"""あなたは日本語の敬語専門家です。以下の英語テキストを日本語に翻訳してください。

敬語レベル設定: {self.config.get('honorific_level', 'polite')}
グローバルガイドライン: {self.config.get('global_guidelines', '')}

英語テキスト: "{msgid}"

要件:
- 敬語レベルに応じた適切な言葉遣いを使用
- 自然な日本語表現
- 元のニュアンスを保持

翻訳のみを出力してください（説明不要）。
"""

        import time
        for attempt in range(max_retries):
            try:
                response = ollama.chat(model=self.model, messages=[
                    {'role': 'user', 'content': prompt}
                ])
                translation = response['message']['content'].strip()
                return translation
            except Exception as e:
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s
                    print(f"   ⚠️  {self.name} error (attempt {attempt+1}/{max_retries}): {e}")
                    print(f"   ⏳ Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    print(f"   ❌ {self.name} failed after {max_retries} attempts: {e}")
                    return ""
        return ""


class EmotionAgent:
    """
    Agent specializing in emotional tone and expression.
    Uses mistral:7b for nuanced emotional understanding.
    """

    def __init__(self, config: Dict, weblate_tool):
        self.name = "EmotionAgent"
        self.model = "qwen2.5:7b"  # Emotional expression
        self.config = config
        self.weblate = weblate_tool

    def process(self, msgid: str, max_retries: int = 3) -> str:
        """Process emotional tone and adjust translation accordingly."""
        emotion_style = self.config.get('emotion_style', 'expressive')

        prompt = f"""You are an expert in emotional expression in Japanese translation.

Emotion Style: {emotion_style}
Source text: "{msgid}"

Translate to Japanese, adjusting emotional tone according to the emotion style:
- subtle: Understated, calm expression
- expressive: Rich emotional expression (default)
- exaggerated: Emphasized, dramatic expression

Output only the translation (no explanation).
"""

        import time
        for attempt in range(max_retries):
            try:
                response = ollama.chat(model=self.model, messages=[
                    {'role': 'user', 'content': prompt}
                ])
                translation = response['message']['content'].strip()
                return translation
            except Exception as e:
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s
                    print(f"   ⚠️  {self.name} error (attempt {attempt+1}/{max_retries}): {e}")
                    print(f"   ⏳ Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    print(f"   ❌ {self.name} failed after {max_retries} attempts: {e}")
                    return ""
        return ""


class CultureAgent:
    """
    Agent specializing in cultural adaptation and localization.
    Uses phi3:medium for efficient cultural context processing.
    """

    def __init__(self, config: Dict, weblate_tool):
        self.name = "CultureAgent"
        self.model = "qwen3:4b"  # Cultural adaptation (lightweight)
        self.config = config
        self.weblate = weblate_tool
        self.glossary = config.get('glossary', {})

    def process(self, msgid: str, max_retries: int = 3) -> str:
        """Apply cultural localization based on glossary."""
        glossary_str = "\n".join([f"- {k}: {v}" for k, v in self.glossary.items()])

        prompt = f"""Cultural localization expert for Japanese translation.

Glossary:
{glossary_str}

Source: "{msgid}"

Apply cultural context and glossary terms. Output only the Japanese translation.
"""

        import time
        for attempt in range(max_retries):
            try:
                response = ollama.chat(model=self.model, messages=[
                    {'role': 'user', 'content': prompt}
                ])
                translation = response['message']['content'].strip()
                return translation
            except Exception as e:
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s
                    print(f"   ⚠️  {self.name} error (attempt {attempt+1}/{max_retries}): {e}")
                    print(f"   ⏳ Retrying in {wait_time}s...")
                    time.sleep(wait_time)
                else:
                    print(f"   ❌ {self.name} failed after {max_retries} attempts: {e}")
                    return ""
        return ""


class QAAgent:
    """
    Agent specializing in quality assurance and consistency checks.
    Uses gemma:2b as a lightweight QA validator.
    """

    def __init__(self, config: Dict, weblate_tool):
        self.name = "QAAgent"
        self.model = "gemma2:9b"  # Quality assurance
        self.config = config
        self.weblate = weblate_tool

    def validate(self, msgid: str, translations: List[str]) -> str:
        """Select best translation from agent proposals."""
        translations_str = "\n".join([f"{i+1}. {t}" for i, t in enumerate(translations)])

        prompt = f"""Quality assurance for Japanese translation.

Original: "{msgid}"

Translation options:
{translations_str}

Select the best option (output only the number 1-{len(translations)}):
"""

        try:
            response = ollama.chat(model=self.model, messages=[
                {'role': 'user', 'content': prompt}
            ])
            choice = response['message']['content'].strip()

            # Clean up output (remove thinking tags and prefixes)
            import re
            choice = re.sub(r'<think>.*?</think>', '', choice, flags=re.DOTALL | re.IGNORECASE)
            choice = re.sub(r'^(Okay|Alright),.*?(translation|translate).*?:\s*', '', choice, flags=re.IGNORECASE)
            choice = choice.strip()

            # Parse choice and return selected translation
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(translations):
                    return translations[idx]
            except ValueError:
                pass
            # Default to first option if parsing fails
            return translations[0] if translations else ""
        except Exception as e:
            print(f"   ⚠️  {self.name} error: {e}")
            return translations[0] if translations else ""


class LALAOrchestrator:
    """Main orchestrator coordinating all 4 agents."""

    def __init__(self, po_file_path, instructions_dir):
        self.po_file_path = Path(po_file_path)
        self.instructions_dir = Path(instructions_dir)

        # Load configuration
        self.config = self._load_config()

        # Initialize Weblate tool
        self.weblate = WeblateToolSimulator(self.po_file_path)

        # Initialize agents
        self.honorific_agent = HonorificAgent(self.config, self.weblate)
        self.emotion_agent = EmotionAgent(self.config, self.weblate)
        self.culture_agent = CultureAgent(self.config, self.weblate)
        self.qa_agent = QAAgent(self.config, self.weblate)

    def _load_config(self) -> Dict:
        """Load configuration from instructions directory."""
        config = {}

        # Load global guidelines
        global_file = self.instructions_dir / 'global.txt'
        if global_file.exists():
            with open(global_file, 'r', encoding='utf-8') as f:
                config['global_guidelines'] = f.read()

        # Load character settings
        char_file = self.instructions_dir / 'characters.json'
        if char_file.exists():
            with open(char_file, 'r', encoding='utf-8') as f:
                chars = json.load(f)
                # Use first character's settings as default
                if chars:
                    config['honorific_level'] = chars[0].get('honorific_level', 'polite')
                    config['emotion_style'] = chars[0].get('emotion_style', 'expressive')

        # Load glossary
        glossary_file = self.instructions_dir / 'glossary.yaml'
        if glossary_file.exists():
            import yaml
            with open(glossary_file, 'r', encoding='utf-8') as f:
                config['glossary'] = yaml.safe_load(f) or {}

        return config

    def process_translations(self):
        """Process all untranslated strings through the 4-agent workflow."""
        po = polib.pofile(self.po_file_path)

        # Find untranslated entries
        untranslated = [entry for entry in po if not entry.msgstr]

        if not untranslated:
            print("✅ All strings already translated!")
            return 0

        print(f"📝 Processing {len(untranslated)} untranslated strings...")
        print(f"🤖 Using 4-agent parallel workflow\n")

        for i, entry in enumerate(untranslated, 1):
            msgid = entry.msgid
            print(f"[{i}/{len(untranslated)}] {msgid[:50]}...")

            # Run 3 translation agents in parallel (simulated)
            translations = []

            print(f"   → {self.honorific_agent.name}...", end=" ")
            t1 = self.honorific_agent.process(msgid)
            if t1:
                translations.append(t1)
                print(f"✓")
            else:
                print("✗")

            print(f"   → {self.emotion_agent.name}...", end=" ")
            t2 = self.emotion_agent.process(msgid)
            if t2:
                translations.append(t2)
                print(f"✓")
            else:
                print("✗")

            print(f"   → {self.culture_agent.name}...", end=" ")
            t3 = self.culture_agent.process(msgid)
            if t3:
                translations.append(t3)
                print(f"✓")
            else:
                print("✗")

            # QA agent selects best translation
            if translations:
                print(f"   → {self.qa_agent.name} (validation)...", end=" ")
                best_translation = self.qa_agent.validate(msgid, translations)
                print(f"✓")

                # Update PO file
                entry.msgstr = best_translation
                print(f"   ✅ Selected: {best_translation[:50]}...\n")
            else:
                print(f"   ⚠️  No translations generated\n")

        # Save updated PO file
        po.save(self.po_file_path)
        print(f"\n💾 Saved translations to: {self.po_file_path}")

        return len(untranslated)


def main():
    """Main entry point."""
    script_dir = Path(__file__).parent
    project_root = script_dir.parent

    po_file = project_root / 'renpy' / 'translations' / 'japanese.po'
    instructions_dir = project_root / 'instructions'

    # Check if PO file exists
    if not po_file.exists():
        print(f"⚠️  PO file not found: {po_file}")
        print("Please run extract_to_po.py first")
        sys.exit(1)

    print("🎭 LALA ADK Orchestrator")
    print("=" * 60)
    print("🤖 Initializing 4-agent system...\n")

    # Create orchestrator
    orchestrator = LALAOrchestrator(po_file, instructions_dir)

    # Process translations
    count = orchestrator.process_translations()

    print("\n" + "=" * 60)
    print(f"✅ Translation complete! Processed {count} strings")
    print("   Next step: Insert translations (python tools/insert_from_po.py)")


if __name__ == '__main__':
    main()
