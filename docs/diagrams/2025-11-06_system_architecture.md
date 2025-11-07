# システムアーキテクチャ図

**作成日**: 2025-11-06
**図番号**: 図1
**タイトル**: LALAシステム全体アーキテクチャ

---

## Mermaid Diagram

```mermaid
graph TB
    subgraph "Input Layer"
        A[Ren'Py Game Script<br/>.rpy files]
    end

    subgraph "Extraction Layer"
        B[PO Extraction Tool<br/>extract_to_po.py]
        C[gettext PO File<br/>japanese.po]
    end

    subgraph "Translation Management Layer"
        D[Weblate<br/>Self-hosted Docker]
        E[(PostgreSQL<br/>Database)]
        F[(Redis<br/>Cache)]
    end

    subgraph "Configuration Layer"
        G[Global Guidelines<br/>global.txt]
        H[Character Settings<br/>characters.json]
        I[Cultural Glossary<br/>glossary.yaml]
        J[Instruction Update<br/>auto_update.py]
    end

    subgraph "AI Agent Layer"
        K[ADK Orchestrator<br/>adk_orchestrator.py]

        subgraph "4 Specialized Agents"
            L1[Honorific Agent<br/>qwen3:8b]
            L2[Emotion Agent<br/>qwen2.5:7b]
            L3[Culture Agent<br/>qwen3:4b]
            L4[QA Agent<br/>gemma2:9b]
        end

        M[Ollama Server<br/>Local LLM Inference]
    end

    subgraph "Integration Layer"
        N[PO Insertion Tool<br/>insert_from_po.py]
    end

    subgraph "Output Layer"
        O[Translated Ren'Py Script<br/>.rpy files]
        P[Game Preview<br/>Ren'Py Engine]
    end

    subgraph "Orchestration"
        Q[Pipeline Automation<br/>run_pipeline.sh]
    end

    %% Data Flow
    A -->|Extract| B
    B -->|Generate| C
    C -->|Upload| D
    D ---|Connect| E
    D ---|Connect| F

    D -->|Pull| K
    G -->|Load| K
    H -->|Load| K
    I -->|Load| K
    J -.->|Update| G
    J -.->|Update| H
    J -.->|Update| I

    K -->|Invoke| L1
    K -->|Invoke| L2
    K -->|Invoke| L3
    K -->|Invoke| L4

    L1 -->|Query| M
    L2 -->|Query| M
    L3 -->|Query| M
    L4 -->|Query| M

    M -.->|Response| L1
    M -.->|Response| L2
    M -.->|Response| L3
    M -.->|Response| L4

    L1 -->|Proposal| L4
    L2 -->|Proposal| L4
    L3 -->|Proposal| L4
    L4 -->|Best Translation| K

    K -->|Update| C
    C -->|Read| N
    N -->|Insert| O
    O -->|Launch| P

    Q -.->|Orchestrate| B
    Q -.->|Orchestrate| K
    Q -.->|Orchestrate| N

    %% Styling
    classDef input fill:#e1f5ff,stroke:#01579b,stroke-width:2px
    classDef tool fill:#fff9c4,stroke:#f57f17,stroke-width:2px
    classDef data fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    classDef agent fill:#ffebee,stroke:#b71c1c,stroke-width:2px
    classDef output fill:#e8f5e9,stroke:#1b5e20,stroke-width:2px
    classDef config fill:#fce4ec,stroke:#880e4f,stroke-width:2px

    class A input
    class B,N,J tool
    class C,E,F data
    class K,L1,L2,L3,L4,M agent
    class O,P output
    class D,G,H,I config
    class Q tool
```

---

## 説明

### レイヤー構成

1. **Input Layer（入力層）**
   - Ren'Py ゲームスクリプト（.rpy）
   - 英語の原文テキスト

2. **Extraction Layer（抽出層）**
   - PO抽出ツール: 翻訳対象文字列を抽出
   - gettext PO形式で出力

3. **Translation Management Layer（翻訳管理層）**
   - Weblate: 自己ホスト型翻訳管理システム
   - PostgreSQL: 翻訳データベース
   - Redis: キャッシュ

4. **Configuration Layer（設定層）**
   - global.txt: グローバル翻訳ガイドライン
   - characters.json: キャラクター別設定（敬語レベル、感情スタイル）
   - glossary.yaml: 文化用語辞書
   - auto_update.py: 自然言語指示による設定更新

5. **AI Agent Layer（AIエージェント層）**
   - ADK Orchestrator: 4エージェント協調制御
   - 4つの特化型エージェント:
     - **Honorific Agent**: 敬語・丁寧語調整
     - **Emotion Agent**: 感情表現調整
     - **Culture Agent**: 文化適応
     - **QA Agent**: 品質保証・選択
   - Ollama Server: ローカルLLM推論エンジン

6. **Integration Layer（統合層）**
   - PO挿入ツール: 翻訳をRen'Pyスクリプトへ統合

7. **Output Layer（出力層）**
   - 翻訳済みRen'Pyスクリプト
   - ゲームプレビュー

8. **Orchestration（オーケストレーション）**
   - Pipeline自動化スクリプト: 全工程の統合実行

### データフローの特徴

- **完全オフライン動作**: すべての処理がローカル環境で完結
- **双方向フロー**: Weblate ↔ ADK間でデータ同期
- **設定駆動**: 自然言語指示で動的に設定変更可能
- **モジュラー設計**: 各コンポーネントが独立して動作

---

## 技術スタック詳細

| コンポーネント | 技術 | バージョン | 役割 |
|--------------|------|----------|------|
| Game Engine | Ren'Py | 8.x | ビジュアルノベルエンジン |
| Translation UI | Weblate | 5.14.1 | 翻訳管理UI |
| Database | PostgreSQL | 15 | 翻訳データ永続化 |
| Cache | Redis | 7 | セッション管理 |
| LLM Server | Ollama | latest | ローカルモデル推論 |
| Models | qwen3, qwen2.5, gemma2 | - | 日本語特化LLM |
| Orchestration | Python + Google ADK | 3.12 | エージェント協調 |
| Data Format | gettext PO | - | 翻訳ファイル形式 |

---

## システムの特徴

### 1. 完全オフライン動作
- ネットワーク接続不要
- データプライバシー確保
- 企業秘密保持対応

### 2. 4エージェント協調
- 各エージェントが専門領域に特化
- 並列処理による高速化
- QAエージェントによる最適選択

### 3. 設定駆動型
- JSON/YAMLで柔軟な設定
- 自然言語指示での動的変更
- キャラクター別カスタマイズ

### 4. モジュラー設計
- 各ツールが独立動作
- テスト・デバッグが容易
- 拡張性が高い

---

## 代替ビュー

### シンプル版（論文用）

```mermaid
graph LR
    A[Ren'Py<br/>Script] --> B[Extract<br/>to PO]
    B --> C[Weblate<br/>Review]
    C --> D[4-Agent<br/>Translation]
    D --> E[Insert<br/>to Script]
    E --> F[Translated<br/>Game]

    G[Instructions] --> D
    H[Ollama<br/>LLMs] --> D

    style D fill:#ffebee,stroke:#b71c1c
    style H fill:#e1f5ff,stroke:#01579b
```

### データフロー版（プレゼン用）

```mermaid
sequenceDiagram
    participant R as Ren'Py
    participant E as Extractor
    participant W as Weblate
    participant A as ADK + 4 Agents
    participant O as Ollama
    participant I as Inserter

    R->>E: .rpy files
    E->>W: japanese.po
    Note over W: Human Review (optional)
    W->>A: Pull translations

    loop For each untranslated string
        A->>O: Query (Honorific)
        O-->>A: Translation 1
        A->>O: Query (Emotion)
        O-->>A: Translation 2
        A->>O: Query (Culture)
        O-->>A: Translation 3
        A->>A: QA Selection
    end

    A->>W: Update translations
    W->>I: Updated PO
    I->>R: Insert translations
```

---

## 使用方法

### Markdown形式として表示
- このファイルをGitHub/GitLabで表示
- Mermaid対応エディタ（VS Code + Mermaid拡張）

### PNG/SVG出力
```bash
# Mermaid CLIを使用
npm install -g @mermaid-js/mermaid-cli
mmdc -i 2025-11-06_system_architecture.md -o system_architecture.png
```

### LaTeX論文への埋め込み
```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=\linewidth]{figures/system_architecture.png}
  \caption{LALAシステム全体アーキテクチャ。
    完全オフライン環境で動作する4エージェント協調型翻訳システム。}
  \label{fig:architecture}
\end{figure}
```

---

**メタデータ**
- **図番号**: 図1
- **使用箇所**: 論文3章, プレゼンスライド7-8
- **更新履歴**: 2025-11-06 初版作成
