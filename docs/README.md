# LALA - ドキュメントインデックス

**プロジェクト**: LALA (Localization Adaptive Language Agent)
**作成日**: 2025-11-06
**ステータス**: 📚 ドキュメント作成中

---

## 📋 ドキュメント一覧

### 評価・分析レポート

| ファイル | 説明 | ステータス |
|---------|------|----------|
| [`../EVALUATION.md`](../EVALUATION.md) | 実装評価レポート（品質・パフォーマンス分析） | ✅ 完成 |
| [`../IMPROVEMENTS.md`](../IMPROVEMENTS.md) | 改善実装ガイド（短期・中期・長期改善案） | ✅ 完成 |

### 学会発表資料

| ファイル | 説明 | ステータス |
|---------|------|----------|
| [`PUBLICATION_PLAN.md`](PUBLICATION_PLAN.md) | 学会発表プラン（論文・スライド構成） | ✅ 完成 |
| `paper/` | 論文本体（日本語・英語） | 🔄 未作成 |
| `presentation/` | 発表スライド | 🔄 未作成 |

### 図表・ダイアグラム

| ファイル | 図番号 | 説明 | ステータス |
|---------|--------|------|----------|
| [`diagrams/2025-11-06_system_architecture.md`](diagrams/2025-11-06_system_architecture.md) | 図1 | システム全体アーキテクチャ | ✅ 完成 |
| [`diagrams/2025-11-06_agent_workflow.md`](diagrams/2025-11-06_agent_workflow.md) | 図2 | 4エージェント協調ワークフロー | ✅ 完成 |
| [`diagrams/2025-11-06_data_flow.md`](diagrams/2025-11-06_data_flow.md) | 図3 | データフロー詳細 | ✅ 完成 |
| `diagrams/2025-11-06_weblate_integration.md` | 図4 | Weblate統合アーキテクチャ | 🔄 未作成 |
| `diagrams/2025-11-06_performance_comparison.md` | 図5 | パフォーマンス比較 | 🔄 未作成 |

---

## 📊 作成状況サマリー

### 完成（5ファイル）
- ✅ 評価レポート
- ✅ 改善ガイド
- ✅ 発表プラン
- ✅ システムアーキテクチャ図
- ✅ エージェントワークフロー図
- ✅ データフロー図

### 作成予定（今週中）
- 🔄 Weblate統合図
- 🔄 パフォーマンス比較グラフ
- 🔄 翻訳品質評価チャート
- 🔄 デモスクリーンショット

### 作成予定（来週以降）
- 📅 論文本体（日本語版）
- 📅 論文本体（英語版）
- 📅 発表スライド（30-40枚）
- 📅 ポスター（オプション）
- 📅 デモ動画（5分）

---

## 🎯 使用目的別ガイド

### 論文執筆に使用
1. **図1-5**: 論文本文に埋め込み
2. **EVALUATION.md**: 実験結果セクションの参考
3. **IMPROVEMENTS.md**: Discussion/Future Workセクションの参考

### 発表スライド作成に使用
1. **system_architecture.md**: スライド7-8（システム概要）
2. **agent_workflow.md**: スライド9-12（4エージェント詳細）
3. **data_flow.md**: スライド13-15（データ処理）
4. **performance_comparison.md**: スライド16-18（評価結果）

### プロジェクト改善に使用
1. **EVALUATION.md**: 現状分析
2. **IMPROVEMENTS.md**: 実装ロードマップ

---

## 📐 図表の表示・出力方法

### Mermaid図の表示

#### VS Codeで表示
```bash
# Mermaid拡張機能をインストール
code --install-extension bierner.markdown-mermaid

# Markdownプレビューで表示（⌘+K V）
```

#### GitHub/GitLabで表示
- リポジトリにpushすれば自動的にレンダリング

#### PNG/SVG出力
```bash
# Mermaid CLIインストール
npm install -g @mermaid-js/mermaid-cli

# PNG出力
mmdc -i diagrams/2025-11-06_system_architecture.md \
     -o diagrams/system_architecture.png \
     -w 1920 -H 1080

# SVG出力（LaTeX用）
mmdc -i diagrams/2025-11-06_agent_workflow.md \
     -o diagrams/agent_workflow.svg
```

### LaTeX論文への埋め込み

```latex
% プリアンブル
\usepackage{graphicx}

% 本文
\begin{figure}[htbp]
  \centering
  \includegraphics[width=\linewidth]{figures/system_architecture.png}
  \caption{LALAシステム全体アーキテクチャ。}
  \label{fig:architecture}
\end{figure}

図\ref{fig:architecture}に示すように、LALAは...
```

---

## 🔗 関連ファイル

### プロジェクトルート
- [`../README.md`](../README.md): プロジェクト概要
- [`../CLAUDE.md`](../CLAUDE.md): 開発ガイド（Claude Code用）
- [`../requirements.txt`](../requirements.txt): Python依存関係
- [`../docker-compose.yml`](../docker-compose.yml): Weblate環境定義

### ソースコード
- `../adk/adk_orchestrator.py`: 4エージェントシステム本体
- `../tools/extract_to_po.py`: PO抽出ツール
- `../tools/insert_from_po.py`: PO挿入ツール
- `../tools/auto_update.py`: 指示更新システム

### 設定ファイル
- `../instructions/global.txt`: グローバルガイドライン
- `../instructions/characters.json`: キャラクター設定
- `../instructions/glossary.yaml`: 文化用語辞書

---

## 📅 今後のスケジュール

### Week 1（11/6-11/12）: データ収集・図表作成
- [x] Day 1 (11/6): システム実装完了、評価レポート作成
- [x] Day 1 (11/6): 改善ガイド作成、発表プラン作成
- [x] Day 1 (11/6): システムアーキテクチャ図作成
- [x] Day 1 (11/6): エージェントワークフロー図作成
- [x] Day 1 (11/6): データフロー図作成
- [ ] Day 2 (11/7): 翻訳完了、品質評価詳細
- [ ] Day 3 (11/8): パフォーマンス測定、追加実験
- [ ] Day 4 (11/9): 残り図表作成（図4-7）
- [ ] Day 5 (11/10): デモスクリーンショット・動画撮影

### Week 2（11/13-11/19）: 論文執筆（初稿）
- [ ] Day 1-2: Introduction + Related Work
- [ ] Day 3-4: System Architecture + Implementation
- [ ] Day 5: Evaluation + Results

### Week 3（11/20-11/26）: 論文推敲
- [ ] Day 1-2: Discussion + Conclusion
- [ ] Day 3: Abstract作成
- [ ] Day 4: 全体推敲・英文校正
- [ ] Day 5: 査読者チェック

### Week 4（11/27-12/3）: 発表資料作成
- [ ] Day 1-3: スライド作成（30-40枚）
- [ ] Day 4: ポスター作成（オプション）
- [ ] Day 5: 発表練習

---

## 💡 執筆Tips

### 論文執筆
- **構成**: Introduction → Related Work → Method → Evaluation → Discussion → Conclusion
- **ページ数**: 8ページ目標（日本語論文）
- **図表**: 最大10個、各図に明確なキャプション
- **参考文献**: 最低20件、最新研究を含める

### スライド作成
- **枚数**: 30-40枚（発表15-20分想定）
- **構成**: タイトル → 背景 → 課題 → 提案 → 評価 → まとめ
- **図表**: 論文の図を流用、適宜簡略化
- **アニメーション**: 重要な遷移のみ

### デモ動画
- **長さ**: 5分以内
- **内容**: 実際のワークフロー実行（extract → translate → insert → preview）
- **ナレーション**: 日本語/英語字幕
- **ツール**: QuickTime Screen Recording / OBS Studio

---

## 🔍 品質チェックリスト

### 図表
- [ ] すべての図に番号とキャプション
- [ ] 論文本文から参照されている
- [ ] 解像度300dpi以上（PNG/JPG）
- [ ] フォントサイズ読みやすい（10pt以上）
- [ ] 色覚多様性対応（カラーブラインド対応）

### 論文
- [ ] アブストラクト200語以内
- [ ] 各セクションのバランス
- [ ] 図表と本文の整合性
- [ ] 参考文献フォーマット統一
- [ ] 英文校正（英語論文の場合）

### スライド
- [ ] タイトルスライドに所属・連絡先
- [ ] 各スライドにタイトル
- [ ] フォントサイズ18pt以上
- [ ] アニメーション過剰でない
- [ ] 発表時間に合った枚数

---

## 📧 問い合わせ

ドキュメントに関する質問・提案:
- GitHub Issues: `https://github.com/username/lala-localization-agent/issues`
- Email: `your-email@example.com`

---

**最終更新**: 2025-11-06
**作成者**: LALA開発チーム
**ライセンス**: MIT License
