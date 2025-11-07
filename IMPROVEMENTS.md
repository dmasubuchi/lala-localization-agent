# LALA - 改善実装ガイド

**バージョン**: v1.0
**作成日**: 2025-11-06
**対象**: LALAプロジェクトのパフォーマンス・品質向上

---

## 目次

1. [即時実装可能な改善（優先度：高）](#1-即時実装可能な改善)
2. [短期改善（1-2週間）](#2-短期改善)
3. [中期改善（2-4週間）](#3-中期改善)
4. [実装手順](#4-実装手順)

---

## 1. 即時実装可能な改善

これらの改善は1時間以内に実装でき、即座に効果が得られます。

### 1.1 QAエージェント出力のクリーンアップ

**問題**: gemma2:9bモデルが `<think>` タグを出力に含める
**影響**: 翻訳結果に不要なテキストが混入
**優先度**: 🔴 高

#### 実装方法

**ファイル**: `adk/adk_orchestrator.py`
**行**: 216-218 (QAAgent.validate メソッド内)

```python
# 修正前
translation = response['message']['content'].strip()
# Parse choice and return selected translation
try:
```

```python
# 修正後
import re

translation = response['message']['content'].strip()

# Remove thinking tags and unwanted prefixes
translation = re.sub(r'<think>.*?</think>', '', translation, flags=re.DOTALL)
translation = re.sub(r'^Okay,.*?translation.*?:\s*', '', translation, flags=re.IGNORECASE)
translation = translation.strip()

# Parse choice and return selected translation
try:
```

**期待効果**:
- `<think>` タグの完全除去
- クリーンな翻訳結果
- 後処理の手間削減

---

### 1.2 エラーハンドリングの強化

**問題**: Ollama接続エラー時にスクリプトが停止
**影響**: 長時間実行後のエラーで進捗が失われる
**優先度**: 🔴 高

#### 実装方法

**ファイル**: `adk/adk_orchestrator.py`
**対象**: 各エージェントの `process()` メソッド

```python
# 修正前（HonorificAgent.process の例）
try:
    response = ollama.chat(model=self.model, messages=[
        {'role': 'user', 'content': prompt}
    ])
    translation = response['message']['content'].strip()
    return translation
except Exception as e:
    print(f"   ⚠️  {self.name} error: {e}")
    return ""
```

```python
# 修正後
import time

def process(self, msgid: str, max_retries: int = 3) -> str:
    """Process with automatic retry on failure."""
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
```

**適用箇所**:
- `HonorificAgent.process()`
- `EmotionAgent.process()`
- `CultureAgent.process()`
- `QAAgent.validate()`

**期待効果**:
- ネットワーク一時的な問題への耐性
- 長時間実行の安定性向上
- エラーログの詳細化

---

### 1.3 進捗ログの改善

**問題**: 処理時間の可視性が低い
**影響**: パフォーマンス分析が困難
**優先度**: 🟡 中

#### 実装方法

**ファイル**: `adk/adk_orchestrator.py`
**対象**: `LALAOrchestrator.process_translations()`

```python
# 修正前
for i, entry in enumerate(untranslated, 1):
    msgid = entry.msgid
    print(f"[{i}/{len(untranslated)}] {msgid[:50]}...")
```

```python
# 修正後
import time

for i, entry in enumerate(untranslated, 1):
    msgid = entry.msgid
    start_time = time.time()

    print(f"\n[{i}/{len(untranslated)}] {msgid[:50]}...")
    print(f"   🕒 Started: {time.strftime('%H:%M:%S')}")

    # ... エージェント処理 ...

    elapsed = time.time() - start_time
    print(f"   ⏱️  Completed in {elapsed:.1f}s")

    # 残り時間の推定
    if i > 0:
        avg_time = (time.time() - start_time_all) / i
        remaining = avg_time * (len(untranslated) - i)
        print(f"   📊 ETA: {remaining/60:.1f} minutes remaining")
```

**期待効果**:
- 処理時間の可視化
- 残り時間の推定
- ボトルネック特定が容易

---

## 2. 短期改善（1-2週間）

### 2.1 真の並列処理実装

**問題**: エージェントが順次実行されている（シミュレート並列）
**影響**: 処理時間が3倍長い
**優先度**: 🔴 高

#### 実装方法

**新ファイル**: `adk/parallel_processor.py`

```python
#!/usr/bin/env python3
"""
Parallel Agent Processor
Executes 3 translation agents in true parallel using multiprocessing.
"""

from multiprocessing import Pool, cpu_count
from typing import List, Tuple
import time


def process_agent_wrapper(args):
    """Wrapper function for parallel processing."""
    agent, msgid = args
    try:
        result = agent.process(msgid)
        return (agent.name, result, True)
    except Exception as e:
        return (agent.name, "", False)


class ParallelOrchestrator:
    """Orchestrator with true parallel execution."""

    def __init__(self, honorific_agent, emotion_agent, culture_agent, qa_agent):
        self.agents = [honorific_agent, emotion_agent, culture_agent]
        self.qa_agent = qa_agent
        self.pool = Pool(processes=min(3, cpu_count()))

    def process_parallel(self, msgid: str) -> str:
        """Process msgid through 3 agents in parallel."""
        # Prepare agent tasks
        tasks = [(agent, msgid) for agent in self.agents]

        # Execute in parallel
        results = self.pool.map(process_agent_wrapper, tasks)

        # Extract successful translations
        translations = [result[1] for result in results if result[2] and result[1]]

        # QA selection
        if translations:
            return self.qa_agent.validate(msgid, translations)
        return ""

    def close(self):
        """Clean up resources."""
        self.pool.close()
        self.pool.join()
```

**統合方法**: `adk/adk_orchestrator.py` の `LALAOrchestrator` クラスを修正

```python
# インポート追加
from adk.parallel_processor import ParallelOrchestrator

# __init__ メソッドに追加
self.parallel = ParallelOrchestrator(
    self.honorific_agent,
    self.emotion_agent,
    self.culture_agent,
    self.qa_agent
)

# process_translations メソッド内
# 修正前
translations = []
t1 = self.honorific_agent.process(msgid)
# ... 順次実行 ...

# 修正後
best_translation = self.parallel.process_parallel(msgid)
entry.msgstr = best_translation
```

**期待効果**:
- 処理時間が **約1/3に短縮**（39分 → 13分）
- CPU/GPU使用率の向上
- 目標30分以内の達成

---

### 2.2 軽量モデル統一オプション

**問題**: 複数の大型モデルが混在
**影響**: メモリ使用量が大きい
**優先度**: 🟡 中

#### 実装方法

**ファイル**: `adk/adk_orchestrator.py`

環境変数でモデル選択を可能にする：

```python
import os

class HonorificAgent:
    def __init__(self, config: Dict, weblate_tool):
        self.name = "HonorificAgent"
        # 環境変数で軽量モードを選択可能
        lightweight = os.getenv('LALA_LIGHTWEIGHT_MODE', 'false').lower() == 'true'
        self.model = "qwen3:4b" if lightweight else "qwen3:8b"
        self.config = config
        self.weblate = weblate_tool
```

**使用方法**:
```bash
# 軽量モード（全エージェントqwen3:4b使用）
export LALA_LIGHTWEIGHT_MODE=true
python adk/adk_orchestrator.py

# 通常モード
python adk/adk_orchestrator.py
```

**期待効果**:
- メモリ使用量削減（20GB → 10GB）
- 処理速度向上（軽量モデルは高速）
- 低スペック環境での動作

---

### 2.3 バッチ処理の最適化

**問題**: POファイルの読み書きが毎回発生
**影響**: I/Oオーバーヘッド
**優先度**: 🟢 低

#### 実装方法

**ファイル**: `adk/adk_orchestrator.py`

```python
# process_translations メソッド内
# 修正前
for i, entry in enumerate(untranslated, 1):
    # ... 翻訳処理 ...
    entry.msgstr = best_translation
    # 毎回保存（オーバーヘッド）
    po.save(self.po_file_path)

# 修正後
batch_size = 10  # 10件ごとに保存
for i, entry in enumerate(untranslated, 1):
    # ... 翻訳処理 ...
    entry.msgstr = best_translation

    # バッチ保存
    if i % batch_size == 0 or i == len(untranslated):
        po.save(self.po_file_path)
        print(f"   💾 Progress saved ({i}/{len(untranslated)})")
```

**期待効果**:
- I/Oオーバーヘッド削減
- 処理速度微増（5-10%）
- 進捗保存の最適化

---

## 3. 中期改善（2-4週間）

### 3.1 Weblate REST API統合

**目的**: Weblate UIとの完全統合
**優先度**: 🟡 中

#### 実装方法

**新ファイル**: `tools/weblate_api.py`

```python
#!/usr/bin/env python3
"""
Weblate REST API Integration
Automates project/component creation and translation management.
"""

import requests
from pathlib import Path


class WeblateAPI:
    """Weblate REST API client."""

    def __init__(self, base_url="http://localhost:8080", token=None):
        self.base_url = base_url
        self.headers = {}
        if token:
            self.headers['Authorization'] = f'Token {token}'

    def create_project(self, name: str, slug: str, source_language="en"):
        """Create a new translation project."""
        url = f"{self.base_url}/api/projects/"
        data = {
            "name": name,
            "slug": slug,
            "source_language": source_language,
            "web": "https://example.com"
        }
        response = requests.post(url, json=data, headers=self.headers)
        return response.json()

    def create_component(self, project_slug: str, name: str, file_format="po"):
        """Create a translation component."""
        url = f"{self.base_url}/api/projects/{project_slug}/components/"
        data = {
            "name": name,
            "slug": name.lower().replace(" ", "-"),
            "file_format": file_format,
            "filemask": "translations/*.po",
            "new_lang": "add"
        }
        response = requests.post(url, json=data, headers=self.headers)
        return response.json()

    def upload_translations(self, project: str, component: str,
                           language: str, po_file: Path):
        """Upload PO file to Weblate."""
        url = f"{self.base_url}/api/translations/{project}/{component}/{language}/file/"
        files = {'file': open(po_file, 'rb')}
        response = requests.post(url, files=files, headers=self.headers)
        return response.json()

    def get_translation_stats(self, project: str, component: str, language: str):
        """Get translation statistics."""
        url = f"{self.base_url}/api/translations/{project}/{component}/{language}/statistics/"
        response = requests.get(url, headers=self.headers)
        return response.json()


def main():
    """Example usage."""
    api = WeblateAPI()

    # Create project
    project = api.create_project("LALA Ren'Py", "lala-renpy")
    print(f"✓ Created project: {project['name']}")

    # Create component
    component = api.create_component("lala-renpy", "Game Script")
    print(f"✓ Created component: {component['name']}")

    # Upload translations
    po_file = Path("renpy/translations/japanese.po")
    result = api.upload_translations("lala-renpy", "game-script", "ja", po_file)
    print(f"✓ Uploaded {result['count']} translations")

    # Get stats
    stats = api.get_translation_stats("lala-renpy", "game-script", "ja")
    print(f"📊 Progress: {stats['translated']}/{stats['total']} strings")


if __name__ == '__main__':
    main()
```

**統合手順**:
1. Weblate UIでAPIトークン生成
2. `run_pipeline.sh` に API呼び出しを追加
3. 自動プロジェクト作成・アップロード

---

### 3.2 Git統合によるリバート機能

**目的**: 翻訳履歴の管理とロールバック
**優先度**: 🟡 中

#### 実装方法

**新ファイル**: `tools/git_manager.py`

```python
#!/usr/bin/env python3
"""
Git Integration for Translation History
Enables version control and rollback functionality.
"""

import subprocess
from pathlib import Path
from datetime import datetime


class GitManager:
    """Manages translation history using Git."""

    def __init__(self, repo_path: Path):
        self.repo_path = repo_path
        self.init_repo()

    def init_repo(self):
        """Initialize Git repository if not exists."""
        git_dir = self.repo_path / '.git'
        if not git_dir.exists():
            subprocess.run(['git', 'init'], cwd=self.repo_path)
            subprocess.run(['git', 'config', 'user.name', 'LALA System'],
                          cwd=self.repo_path)
            subprocess.run(['git', 'config', 'user.email', 'lala@localhost'],
                          cwd=self.repo_path)

    def commit_translation(self, message: str = None):
        """Commit current translation state."""
        if not message:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            message = f"Auto-commit: Translation update at {timestamp}"

        subprocess.run(['git', 'add', 'renpy/translations/'], cwd=self.repo_path)
        subprocess.run(['git', 'commit', '-m', message], cwd=self.repo_path)

        # Get commit hash
        result = subprocess.run(['git', 'rev-parse', 'HEAD'],
                               cwd=self.repo_path,
                               capture_output=True,
                               text=True)
        return result.stdout.strip()

    def list_commits(self, limit: int = 10):
        """List recent translation commits."""
        result = subprocess.run(['git', 'log', '--oneline', f'-{limit}'],
                               cwd=self.repo_path,
                               capture_output=True,
                               text=True)
        return result.stdout.strip().split('\n')

    def rollback(self, commit_hash: str):
        """Rollback to specific commit."""
        subprocess.run(['git', 'checkout', commit_hash,
                       'renpy/translations/'],
                      cwd=self.repo_path)
        return True

    def create_branch(self, branch_name: str):
        """Create a new translation branch."""
        subprocess.run(['git', 'checkout', '-b', branch_name],
                      cwd=self.repo_path)


def main():
    """Example usage."""
    git = GitManager(Path.cwd())

    # Commit current state
    commit_hash = git.commit_translation("Before ADK orchestration")
    print(f"✓ Committed: {commit_hash[:8]}")

    # List history
    commits = git.list_commits(5)
    print("\n📜 Recent commits:")
    for commit in commits:
        print(f"  {commit}")

    # Rollback (example)
    # git.rollback(commit_hash)
    # print(f"✓ Rolled back to {commit_hash[:8]}")


if __name__ == '__main__':
    main()
```

**統合**: `run_pipeline.sh` に追加

```bash
# Before translation
python tools/git_manager.py commit "Before translation: $(date)"

# After translation
python tools/git_manager.py commit "After ADK translation: $(date)"

# Rollback if needed
# python tools/git_manager.py rollback <commit_hash>
```

---

### 3.3 プロンプトテンプレート管理

**目的**: プロンプトの一元管理と最適化
**優先度**: 🟢 低

#### 実装方法

**新ファイル**: `instructions/prompts.yaml`

```yaml
# Agent Prompt Templates
honorific_agent:
  system: |
    あなたは日本語の敬語専門家です。
    キャラクターの設定に応じた適切な敬語レベルで翻訳してください。

  user_template: |
    以下の英語テキストを日本語に翻訳してください。

    敬語レベル設定: {honorific_level}
    キャラクター: {character_name}
    グローバルガイドライン: {global_guidelines}

    英語テキスト: "{msgid}"

    要件:
    - 敬語レベルに応じた適切な言葉遣いを使用
    - 自然な日本語表現
    - 元のニュアンスを保持

    翻訳のみを出力してください（説明不要）。

emotion_agent:
  system: |
    You are an expert in emotional expression in Japanese translation.
    Adjust the emotional tone according to character settings.

  user_template: |
    Translate to Japanese with appropriate emotional expression.

    Emotion Style: {emotion_style}
    Character: {character_name}
    Source text: "{msgid}"

    Guidelines:
    - subtle: Understated, calm expression
    - expressive: Rich emotional expression (default)
    - exaggerated: Emphasized, dramatic expression

    Output only the translation (no explanation).

qa_agent:
  system: |
    You are a quality assurance specialist for Japanese translations.
    Select the best translation from multiple options.

  user_template: |
    Select the best Japanese translation.

    Original: "{msgid}"

    Translation options:
    {translations_list}

    Output ONLY the number (1-{count}) of the best translation.
    Do NOT include thinking process or explanations.
```

**読み込みコード**: `adk/adk_orchestrator.py`

```python
import yaml

class HonorificAgent:
    def __init__(self, config: Dict, weblate_tool, prompts: Dict):
        self.name = "HonorificAgent"
        self.model = "qwen3:8b"
        self.config = config
        self.weblate = weblate_tool
        self.prompts = prompts.get('honorific_agent', {})

    def process(self, msgid: str) -> str:
        """Process using template."""
        prompt_template = self.prompts.get('user_template', '')
        prompt = prompt_template.format(
            msgid=msgid,
            honorific_level=self.config.get('honorific_level', 'polite'),
            character_name=self.config.get('character_name', 'Unknown'),
            global_guidelines=self.config.get('global_guidelines', '')
        )

        # ... rest of the processing
```

---

## 4. 実装手順

### 4.1 優先順位付き実装計画

#### Week 1: 即時改善
- [ ] Day 1: QAエージェント出力クリーンアップ実装
- [ ] Day 2: エラーハンドリング強化（全エージェント）
- [ ] Day 3: 進捗ログ改善
- [ ] Day 4-5: テスト・検証

#### Week 2: 並列処理
- [ ] Day 1-2: ParallelOrchestrator実装
- [ ] Day 3: 統合とテスト
- [ ] Day 4: パフォーマンス測定
- [ ] Day 5: ドキュメント更新

#### Week 3-4: API統合・Git統合
- [ ] Week 3: Weblate API統合
- [ ] Week 4: Git統合とリバート機能

### 4.2 テスト計画

```bash
# 1. 単体テスト
pytest tests/test_agents.py
pytest tests/test_parallel.py

# 2. 統合テスト
bash tests/integration_test.sh

# 3. パフォーマンステスト
python tests/benchmark.py
```

### 4.3 ロールバック計画

各改善実装前にバックアップ：

```bash
# バックアップ作成
cp adk/adk_orchestrator.py adk/adk_orchestrator.py.backup.$(date +%Y%m%d)

# 問題発生時のロールバック
cp adk/adk_orchestrator.py.backup.20251106 adk/adk_orchestrator.py
```

---

## 5. 期待効果サマリー

| 改善項目 | 処理時間削減 | 品質向上 | 実装難易度 |
|---------|------------|---------|-----------|
| QAクリーンアップ | - | ⭐⭐⭐⭐⭐ | 🟢 易 |
| エラーハンドリング | - | ⭐⭐⭐⭐ | 🟢 易 |
| 並列処理 | -67% | - | 🟡 中 |
| 軽量モデル | -30% | ⭐⭐⭐ | 🟢 易 |
| バッチ処理 | -10% | - | 🟢 易 |
| Weblate API | - | ⭐⭐⭐ | 🟡 中 |
| Git統合 | - | ⭐⭐⭐⭐ | 🟡 中 |

**総合効果予測**:
- 処理時間: 39分 → **約12分**（-70%）
- 翻訳品質: 維持または向上
- システム安定性: 大幅向上

---

## 6. 追加リソース

### 6.1 参考ドキュメント

- [Python multiprocessing公式ドキュメント](https://docs.python.org/3/library/multiprocessing.html)
- [Weblate REST API](https://docs.weblate.org/en/latest/api.html)
- [Ollama Python Client](https://github.com/ollama/ollama-python)

### 6.2 コミュニティ

- GitHub Issues: プロジェクトのissueトラッカー
- Discussion Forum: 実装相談・質問

---

**次のアクション**: 即時改善（1.1-1.3）を実装して効果を測定

**レビュー予定**: 各改善実装後に本ドキュメントを更新
