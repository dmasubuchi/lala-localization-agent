# 学会発表プラン - LALA論文・資料作成

**作成日**: 2025-11-06
**対象学会**: 情報処理学会 / 言語処理学会 / HCI系国際会議
**プロジェクト**: LALA (Localization Adaptive Language Agent)

---

## 1. 発表目標

### 1.1 論文タイトル候補

1. **日本語版**:
   - 「完全オフライン環境で動作する多エージェントLLMシステムによるゲーム翻訳ワークフローの実装と評価」
   - 「4エージェント協調型LLMを用いた文脈適応型ローカライゼーションシステムLALAの提案」
   - 「ビジュアルノベル翻訳における敬語レベル・感情表現・文化適応の自動調整手法」

2. **英語版** (国際会議用):
   - "LALA: Localization Adaptive Language Agent with 4-Agent LLM Collaboration for Offline Game Translation"
   - "Context-Aware Game Translation using Multi-Agent LLM System with Honorific, Emotional, and Cultural Adaptation"
   - "A Fully Offline Multi-Agent Architecture for Visual Novel Localization with Character-Specific Style Transfer"

### 1.2 投稿先候補

#### 国内学会
- **情報処理学会**: 自然言語処理研究会（NL研究会）
- **言語処理学会**: 年次大会（NLP2026）
- **エンタテインメントコンピューティング研究会**

#### 国際会議
- **ACL/EMNLP**: 自然言語処理トップ会議
- **CHI/UIST**: HCI系（ツール・システムとして）
- **LREC-COLING**: 言語資源・計算言語学

---

## 2. 論文構成

### 2.1 構成案（日本語論文: 8ページ想定）

```
1. はじめに（1ページ）
   1.1 背景と動機
   1.2 研究目的
   1.3 貢献

2. 関連研究（1ページ）
   2.1 ゲームローカライゼーションツール
   2.2 LLMを用いた機械翻訳
   2.3 多エージェント協調システム

3. LALAシステム（2.5ページ）
   3.1 システムアーキテクチャ
   3.2 4エージェント設計
   3.3 オフライン動作環境
   3.4 設定駆動型ワークフロー

4. 実装（1.5ページ）
   4.1 技術スタック
   4.2 エージェント実装詳細
   4.3 Weblate統合

5. 評価実験（1.5ページ）
   5.1 実験設定
   5.2 翻訳品質評価
   5.3 パフォーマンス評価
   5.4 ユーザビリティ評価

6. 考察（0.5ページ）
   6.1 結果の分析
   6.2 制約と限界

7. まとめと今後の課題（0.5ページ）

参考文献
```

### 2.2 構成案（英語論文: ACL形式 8ページ）

```
Abstract (200 words)

1. Introduction (1 page)
   - Motivation
   - Research Questions
   - Contributions

2. Related Work (1 page)
   - Game Localization Tools
   - LLM-based Translation
   - Multi-Agent Systems

3. LALA Architecture (2 pages)
   - System Overview
   - Four-Agent Design
      - Honorific Agent
      - Emotion Agent
      - Culture Agent
      - QA Agent
   - Offline Infrastructure
   - Instruction-Driven Configuration

4. Implementation (1.5 pages)
   - Technical Stack
   - Agent Implementation
   - Weblate Integration
   - Ren'Py Workflow

5. Evaluation (2 pages)
   - Experimental Setup
   - Translation Quality
   - Performance Analysis
   - User Study (optional)

6. Discussion (0.5 pages)
   - Implications
   - Limitations

7. Conclusion and Future Work (0.5 pages)

References
```

---

## 3. 図表リスト

### 3.1 必須図表

#### 図1: システムアーキテクチャ全体図
```
ファイル名: 2025-11-06_system_architecture.md
形式: Mermaid diagram
内容: Ren'Py → PO抽出 → Weblate → 4エージェント → PO挿入 → Ren'Py
```

#### 図2: 4エージェントワークフロー
```
ファイル名: 2025-11-06_agent_workflow.md
形式: Mermaid sequence diagram
内容:
  - 入力文字列
  - 3エージェント並列処理
  - QAエージェントによる選択
  - 出力
```

#### 図3: データフロー図
```
ファイル名: 2025-11-06_data_flow.md
形式: Mermaid flowchart
内容: 各コンポーネント間のデータ受け渡し
```

#### 表1: エージェント設計詳細
```
| エージェント | 役割 | モデル | プロンプト戦略 |
|------------|------|-------|--------------|
| Honorific  | 敬語調整 | qwen3:8b | 日本語プロンプト |
| Emotion    | 感情表現 | qwen2.5:7b | 英語プロンプト |
| Culture    | 文化適応 | qwen3:4b | 用語集参照 |
| QA         | 品質保証 | gemma2:9b | 選択タスク |
```

#### 図4: 翻訳品質評価結果
```
ファイル名: 2025-11-06_quality_evaluation.md
形式: レーダーチャート（Mermaid pie/bar chart）
内容: 自然さ、正確性、文脈適合性、用語統一性、敬語レベル
```

#### 図5: パフォーマンス比較
```
ファイル名: 2025-11-06_performance_comparison.md
形式: 棒グラフ
内容:
  - 目標: 30分
  - 実測（初回）: 39分
  - 改善後予測: 12分
```

### 3.2 補足資料

#### 図6: Weblate統合アーキテクチャ
```
Docker compose構成図
- PostgreSQL
- Redis
- Weblate
```

#### 図7: 指示更新システム
```
自然言語 → JSON/YAML変換フロー
```

#### 表2: 技術スタック
```
| 層 | 技術 | バージョン | 役割 |
|----|------|----------|------|
| Game Engine | Ren'Py | 8.x | ゲームエンジン |
| Translation | Weblate | 5.14.1 | 翻訳管理 |
| LLM | Ollama | latest | ローカル推論 |
| Orchestration | Python + ADK | 3.12 | ワークフロー制御 |
```

---

## 4. 作成スケジュール

### Week 1: データ収集・分析
- [x] Day 1: システム実装完了
- [ ] Day 2: 翻訳完了、品質評価
- [ ] Day 3: パフォーマンス測定
- [ ] Day 4: 追加実験（指示更新テスト）
- [ ] Day 5: データ整理

### Week 2: 図表作成
- [ ] Day 1: アーキテクチャ図（Mermaid）
- [ ] Day 2: ワークフロー図・データフロー図
- [ ] Day 3: 評価結果グラフ
- [ ] Day 4: テーブル作成
- [ ] Day 5: スクリーンショット・デモ動画

### Week 3: 論文執筆（初稿）
- [ ] Day 1-2: Introduction + Related Work
- [ ] Day 3-4: System Architecture + Implementation
- [ ] Day 5: Evaluation

### Week 4: 論文執筆（推敲）
- [ ] Day 1-2: Discussion + Conclusion
- [ ] Day 3: Abstract作成
- [ ] Day 4: 全体推敲・英文校正
- [ ] Day 5: 査読者チェック

### Week 5: 発表資料作成
- [ ] Day 1-3: スライド作成（30-40枚）
- [ ] Day 4: ポスター作成（オプション）
- [ ] Day 5: 発表練習

---

## 5. 作成物リスト

### 5.1 論文

#### ファイル構成
```
docs/
├── paper/
│   ├── 2025-11-06_lala_paper_jp.md       # 日本語論文本体
│   ├── 2025-11-06_lala_paper_en.md       # 英語論文本体
│   ├── abstract_jp.txt                    # 日本語アブストラクト
│   ├── abstract_en.txt                    # 英語アブストラクト
│   └── references.bib                     # BibTeX参考文献
```

#### 執筆ガイドライン
- **ページ数**: 8ページ（参考文献除く）
- **フォーマット**: Markdown → LaTeX/PDF変換
- **図表**: 最大10個
- **参考文献**: 最低20件

### 5.2 図表

#### Mermaidダイアグラム
```
docs/
├── diagrams/
│   ├── 2025-11-06_system_architecture.md
│   ├── 2025-11-06_agent_workflow.md
│   ├── 2025-11-06_data_flow.md
│   ├── 2025-11-06_weblate_integration.md
│   ├── 2025-11-06_instruction_update.md
│   └── 2025-11-06_deployment.md
```

#### グラフ・チャート
```
docs/
├── charts/
│   ├── 2025-11-06_quality_evaluation.png
│   ├── 2025-11-06_performance_comparison.png
│   ├── 2025-11-06_resource_usage.png
│   └── 2025-11-06_agent_contribution.png
```

### 5.3 発表スライド

#### ファイル構成
```
docs/
├── presentation/
│   ├── 2025-11-06_lala_slides.md          # Marp/reveal.js用Markdown
│   ├── 2025-11-06_lala_slides.pdf         # PDF版
│   └── speaker_notes.md                    # 発表原稿
```

#### スライド構成（30枚想定）
```
1. タイトル (1)
2. 自己紹介 (1)
3. 背景・動機 (3)
4. 研究課題 (2)
5. 関連研究 (3)
6. LALAシステム概要 (2)
7. アーキテクチャ詳細 (4)
8. 4エージェント設計 (5)
9. 実装詳細 (3)
10. 評価実験 (4)
11. 結果・考察 (3)
12. デモ動画 (1)
13. まとめ (1)
14. 今後の課題 (1)
15. 質疑応答 (1)
```

### 5.4 補足資料

#### デモ素材
```
docs/
├── demo/
│   ├── screenshots/
│   │   ├── 01_renpy_original.png
│   │   ├── 02_po_extraction.png
│   │   ├── 03_weblate_ui.png
│   │   ├── 04_agent_processing.png
│   │   └── 05_translated_game.png
│   └── videos/
│       └── 2025-11-06_lala_demo.mp4       # 5分デモ動画
```

#### サンプルコード
```
docs/
├── code_samples/
│   ├── agent_implementation.py
│   ├── parallel_orchestrator.py
│   └── weblate_integration.py
```

---

## 6. 評価実験計画

### 6.1 翻訳品質評価

#### 評価手法
1. **自動評価指標**:
   - BLEU score（参照翻訳との比較）
   - COMET score（文脈適合性）
   - Character Error Rate

2. **人間評価**:
   - 5段階評価（自然さ、正確性、文脈適合性）
   - ネイティブスピーカー3名
   - サンプル: 30文字列全て

#### 比較対象
- Google Translate（ベースライン）
- DeepL（商用システム）
- LALA（提案手法）
- Human Translation（参照）

### 6.2 パフォーマンス評価

#### 測定項目
- 処理時間（文字列数 vs 時間）
- リソース使用量（CPU, GPU, メモリ）
- スループット（文字列/分）

#### 実験条件
- 環境: MacBook M4, 128GB RAM
- データセット:
  - 小規模: 30文字列（本実装）
  - 中規模: 500文字列（追加テスト）
  - 大規模: 2,000語（目標）

### 6.3 ユーザビリティ評価（オプション）

#### 評価項目
- SUS (System Usability Scale)
- 翻訳者インタビュー
- ワークフロー効率性

#### 参加者
- プロ翻訳者: 3名
- ゲーム開発者: 2名
- 一般ユーザー: 5名

---

## 7. 投稿準備

### 7.1 投稿前チェックリスト

#### 論文内容
- [ ] アブストラクト明確
- [ ] Introduction に貢献明記
- [ ] 図表に番号・キャプション
- [ ] 参考文献フォーマット統一
- [ ] 数式・記号の一貫性
- [ ] 謝辞（必要に応じて）

#### 技術的要件
- [ ] 匿名化（査読付きの場合）
- [ ] ページ数制限遵守
- [ ] フォーマット準拠（LaTeX/Word）
- [ ] 図表の解像度確認（300dpi以上）
- [ ] 補足資料の準備

#### 倫理審査
- [ ] IRB承認（人間評価実施の場合）
- [ ] データプライバシー確認
- [ ] オープンソースライセンス明記

### 7.2 投稿スケジュール

#### 情報処理学会 NL研究会
- **締切**: 発表会の1ヶ月前
- **査読**: なし（発表申込制）
- **ページ数**: 6-8ページ

#### 言語処理学会 NLP2026
- **締切**: 2025年12月頃
- **査読**: あり
- **ページ数**: 4ページ（ショート）/ 8ページ（ロング）

#### ACL 2026
- **締切**: 2026年2月頃
- **査読**: 二重盲検査読
- **ページ数**: 8ページ + 参考文献

---

## 8. リポジトリ公開準備

### 8.1 GitHub公開内容

#### 公開ファイル
```
lala-localization-agent/
├── README.md                    # 更新: 論文リンク追加
├── CLAUDE.md                    # プロジェクトガイド
├── LICENSE                      # MITライセンス
├── docs/
│   ├── paper/                   # 論文PDF
│   ├── presentation/            # 発表資料
│   └── diagrams/                # 図表
├── adk/                         # ソースコード
├── tools/                       # ツール群
├── instructions/                # 設定ファイル
└── examples/                    # サンプル
```

#### ドキュメント整備
- [ ] README.md更新（論文引用情報）
- [ ] CITATION.cff作成
- [ ] インストールガイド
- [ ] チュートリアル動画

### 8.2 デモサイト

#### オプション: GitHub Pages
```
https://username.github.io/lala-localization-agent/

内容:
- プロジェクト概要
- デモ動画
- 論文PDF
- インタラクティブデモ
```

---

## 9. 次のアクション

### 今日中（2025-11-06）
- [x] 翻訳処理実行中（8/30完了）
- [x] 評価レポート作成（EVALUATION.md）
- [x] 改善提案作成（IMPROVEMENTS.md）
- [x] 発表プラン作成（本ファイル）
- [ ] 翻訳完了待機・検証

### 明日（2025-11-07）
- [ ] 追加実験（指示更新システム、リバート機能）
- [ ] パフォーマンス詳細測定
- [ ] 図表作成開始（システムアーキテクチャ図）

### 今週中
- [ ] 全図表完成
- [ ] 論文初稿執筆開始
- [ ] デモ動画撮影

---

**作成者**: LALA開発チーム
**最終更新**: 2025-11-06
**ステータス**: 📋 プラン策定完了、実装継続中
