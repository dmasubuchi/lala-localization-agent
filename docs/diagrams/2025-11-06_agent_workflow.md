# 4エージェントワークフロー図

**作成日**: 2025-11-06
**図番号**: 図2
**タイトル**: 4エージェント協調翻訳ワークフロー

---

## Mermaid Sequence Diagram

```mermaid
sequenceDiagram
    participant PO as PO File<br/>(japanese.po)
    participant ORC as ADK Orchestrator
    participant H as Honorific Agent<br/>(qwen3:8b)
    participant E as Emotion Agent<br/>(qwen2.5:7b)
    participant C as Culture Agent<br/>(qwen3:4b)
    participant Q as QA Agent<br/>(gemma2:9b)
    participant OLL as Ollama Server

    Note over PO,OLL: 処理開始: 未翻訳文字列 "Hello! My name is Alex."

    PO->>ORC: Load untranslated strings
    ORC->>ORC: For each string (30 total)

    rect rgb(255, 240, 240)
        Note over ORC,Q: Phase 1: 並列翻訳生成（3エージェント）

        par Honorific Agent
            ORC->>H: Process("Hello! My name is Alex.")
            H->>H: Build prompt with:<br/>- Honorific level: polite<br/>- Character: Protagonist<br/>- Global guidelines
            H->>OLL: Query with Japanese prompt
            OLL-->>H: "こんにちは！私の名前はアレックスです。"
            H-->>ORC: Translation 1
        and Emotion Agent
            ORC->>E: Process("Hello! My name is Alex.")
            E->>E: Build prompt with:<br/>- Emotion style: expressive<br/>- Character traits
            E->>OLL: Query with English prompt
            OLL-->>E: "こんにちは！僕はアレックスって言います！"
            E-->>ORC: Translation 2
        and Culture Agent
            ORC->>C: Process("Hello! My name is Alex.")
            C->>C: Build prompt with:<br/>- Glossary terms<br/>- Cultural context
            C->>OLL: Query with context
            OLL-->>C: "はじめまして、アレックスです。"
            C-->>ORC: Translation 3
        end
    end

    rect rgb(240, 255, 240)
        Note over ORC,Q: Phase 2: QA評価と選択

        ORC->>Q: Validate(original, [T1, T2, T3])
        Q->>Q: Analyze all proposals:<br/>1. "...です。" (polite)<br/>2. "...！" (expressive)<br/>3. "はじめまして..." (formal)
        Q->>OLL: Query for best selection
        OLL-->>Q: Selection: #2 (best balance)
        Q->>Q: Clean output:<br/>- Remove <think> tags<br/>- Validate format
        Q-->>ORC: Selected: "こんにちは！僕はアレックスって言います！"
    end

    ORC->>PO: Update msgstr in PO file
    PO-->>ORC: Save confirmed

    Note over PO,OLL: 次の文字列へ（29文字列残り）

    loop Repeat for all 30 strings
        ORC->>ORC: Process next string
    end

    Note over PO,OLL: 処理完了: 30/30 strings translated
```

---

## ワークフロー詳細説明

### Phase 1: 並列翻訳生成

#### 1. Honorific Agent（敬語エージェント）
**役割**: 日本語の敬語レベルに特化
**モデル**: qwen3:8b（日本語最適化）
**プロンプト戦略**:
- 日本語プロンプト使用
- キャラクター設定から敬語レベルを読み込み
  - `casual`: タメ口、砕けた表現
  - `polite`: 丁寧語（です・ます）
  - `very_polite`: 敬語（ございます、いらっしゃいます）
- グローバルガイドラインを参照

**出力例**:
```
入力: "Hello! My name is Alex."
設定: honorific_level = "polite"
出力: "こんにちは！私の名前はアレックスです。"
```

#### 2. Emotion Agent（感情エージェント）
**役割**: 感情表現の調整
**モデル**: qwen2.5:7b（感情理解）
**プロンプト戦略**:
- 英語プロンプト使用（感情ニュアンス保持）
- 感情スタイル設定:
  - `subtle`: 控えめ、淡々とした表現
  - `expressive`: 豊かな感情表現（デフォルト）
  - `exaggerated`: 大げさ、強調された表現
- 感嘆符、疑問符の使用調整

**出力例**:
```
入力: "Hello! My name is Alex."
設定: emotion_style = "expressive"
出力: "こんにちは！僕はアレックスって言います！"
```

#### 3. Culture Agent（文化エージェント）
**役割**: 文化適応と用語統一
**モデル**: qwen3:4b（軽量・高速）
**プロンプト戦略**:
- 用語集（glossary.yaml）を参照
- 文化的文脈を考慮
  - 日本語文化用語: senpai → 先輩
  - 挨拶表現の調整
- 形式的/非形式的表現の選択

**出力例**:
```
入力: "Hello! My name is Alex."
用語集: friend → 友達
出力: "はじめまして、アレックスです。"
```

### Phase 2: QA評価と選択

#### 4. QA Agent（品質保証エージェント）
**役割**: 最適翻訳の選択
**モデル**: gemma2:9b（高精度評価）
**評価基準**:
1. **正確性**: 原文の意味を正しく伝えているか
2. **自然さ**: ネイティブが使う表現か
3. **文脈適合性**: キャラクター設定に合っているか
4. **一貫性**: 以前の翻訳との統一性

**選択プロセス**:
```python
# 3つの翻訳案を受け取る
translations = [
    "こんにちは！私の名前はアレックスです。",  # Honorific
    "こんにちは！僕はアレックスって言います！",  # Emotion
    "はじめまして、アレックスです。"            # Culture
]

# LLMに最適案の選択を依頼
best = qa_agent.validate(original, translations)
# => 2 (Emotion Agentの案を選択)
```

**出力クリーンアップ**:
```python
# <think> タグの除去
output = re.sub(r'<think>.*?</think>', '', raw_output, flags=re.DOTALL)

# 前後の空白削除
output = output.strip()
```

---

## エージェント間の協調

### 協調戦略

```mermaid
graph TD
    A[入力文字列] --> B{キャラクター判定}

    B -->|Protagonist| C[polite + expressive]
    B -->|Friend| D[casual + expressive]
    B -->|Elder| E[very_polite + subtle]
    B -->|Narrator| F[polite + subtle]

    C --> G[3エージェント並列処理]
    D --> G
    E --> G
    F --> G

    G --> H[QA評価]

    H --> I{品質チェック}
    I -->|Pass| J[PO更新]
    I -->|Fail| K[再処理]
    K --> G

    J --> L[次の文字列]

    style G fill:#ffebee
    style H fill:#e8f5e9
    style I fill:#fff9c4
```

### 協調のメリット

1. **専門性の活用**
   - 各エージェントが得意分野に集中
   - 高品質な翻訳案を複数生成

2. **多様性の確保**
   - 異なる視点からの翻訳
   - 偏りの軽減

3. **品質保証**
   - QAエージェントによる客観的評価
   - 最適案の自動選択

4. **柔軟性**
   - 設定変更で容易にカスタマイズ
   - キャラクター別の調整が可能

---

## パフォーマンス特性

### 処理時間の内訳（1文字列あたり）

```mermaid
pie title 処理時間配分（1文字列 = 約70秒）
    "Honorific Agent" : 20
    "Emotion Agent" : 20
    "Culture Agent" : 20
    "QA Agent" : 8
    "オーバーヘッド" : 2
```

### 並列化の効果

**現状（シミュレート並列）**:
```
Total = Honorific + Emotion + Culture + QA + Overhead
     = 20s + 20s + 20s + 8s + 2s
     = 70s/string
```

**改善後（真の並列処理）**:
```
Total = max(Honorific, Emotion, Culture) + QA + Overhead
     = max(20s, 20s, 20s) + 8s + 2s
     = 30s/string
     = 43%削減 ✓
```

---

## エラーハンドリング

### エージェント失敗時のフォールバック

```mermaid
graph LR
    A[Agent Process] --> B{Success?}
    B -->|Yes| C[Return Translation]
    B -->|No| D[Retry 1]
    D --> E{Success?}
    E -->|Yes| C
    E -->|No| F[Retry 2]
    F --> G{Success?}
    G -->|Yes| C
    G -->|No| H[Return Empty]

    H --> I[QA uses remaining<br/>translations]

    style B fill:#fff9c4
    style E fill:#fff9c4
    style G fill:#fff9c4
    style H fill:#ffcdd2
    style I fill:#e8f5e9
```

### リトライ戦略

```python
def process_with_retry(agent, msgid, max_retries=3):
    for attempt in range(max_retries):
        try:
            return agent.process(msgid)
        except Exception as e:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff
                time.sleep(wait_time)
            else:
                log_error(f"{agent.name} failed: {e}")
                return ""  # 空文字列で続行
```

---

## 実験結果（初回実行）

### 翻訳生成状況

| エージェント | 成功率 | 平均処理時間 | 品質スコア |
|------------|-------|------------|----------|
| Honorific | 100% | 20s | ⭐⭐⭐⭐⭐ |
| Emotion | 100% | 22s | ⭐⭐⭐⭐⭐ |
| Culture | 100% | 18s | ⭐⭐⭐⭐ |
| QA | 100% | 8s | ⭐⭐⭐⭐ |

### QA選択の傾向

```
Honorific Agent選択: 30%
Emotion Agent選択: 50%  ← 最多
Culture Agent選択: 20%
```

**分析**: Emotion Agentの翻訳が感情表現と文脈適合性のバランスが良い

---

## 拡張性

### 追加エージェントの統合

```mermaid
graph TB
    A[Orchestrator] --> B[Existing 3 Agents]
    A --> C[New Agent]

    B --> D[QA Agent]
    C --> D

    D --> E[Best Selection]

    style C fill:#c8e6c9
```

可能な拡張:
- **Style Agent**: 文体統一（です・ます vs だ・である）
- **Slang Agent**: 若者言葉、ネットスラング対応
- **Accessibility Agent**: やさしい日本語変換

---

## 使用方法

### LaTeX論文への埋め込み

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.9\linewidth]{figures/agent_workflow.png}
  \caption{4エージェント協調翻訳ワークフロー。
    Phase 1で3エージェントが並列に翻訳案を生成し、
    Phase 2でQAエージェントが最適案を選択する。}
  \label{fig:workflow}
\end{figure}
```

### プレゼンスライドでの説明

1. **スライド1**: 全体フロー（Sequence Diagram）
2. **スライド2**: 各エージェントの役割詳細
3. **スライド3**: 協調戦略とメリット
4. **スライド4**: パフォーマンス特性

---

**メタデータ**
- **図番号**: 図2
- **使用箇所**: 論文3.2節, プレゼンスライド9-12
- **更新履歴**: 2025-11-06 初版作成
