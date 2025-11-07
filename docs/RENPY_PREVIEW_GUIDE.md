# Ren'Py プレビュー手順

**作成日**: 2025-11-06
**対象**: 翻訳結果の視覚的確認

---

## 前提条件

### 1. Ren'Pyのインストール

#### macOS（Homebrew経由）
```bash
brew install --cask renpy
```

#### 手動インストール
1. [Ren'Py公式サイト](https://www.renpy.org/latest.html)からダウンロード
2. アプリケーションフォルダにコピー
3. ターミナルから実行できるようにパスを設定（オプション）

---

## プレビュー手順

### 方法1: コマンドラインから起動

```bash
# プロジェクトディレクトリから
renpy renpy/game

# またはフルパス指定
/Applications/renpy.app/Contents/MacOS/renpy /Users/matthew/work/lala-localization-agent/renpy/game
```

### 方法2: Ren'Py Launcherから起動

1. **Ren'Py Launcherを開く**
   ```bash
   open /Applications/renpy.app
   ```

2. **プロジェクトを選択**
   - 「Projects」タブで `lala-localization-agent/renpy` を選択
   - または「Open Directory」で `renpy/game` を指定

3. **「Launch Project」をクリック**

---

## 日本語表示の確認方法

### 起動時の言語設定

Ren'Pyゲームを起動すると、デフォルトでは英語が表示されます。

#### 言語切り替え手順

1. **ゲーム起動**
2. **設定メニューを開く**
   - タイトル画面で「Preferences」または「設定」
3. **言語選択**
   - 「Language」設定で「日本語」を選択
4. **ゲームを再起動** または設定が即座に反映される

---

## 確認ポイント

### 1. 翻訳の表示確認

#### タイトル画面
```
原文: "Welcome to LALA Localization Demo!"
翻訳: "ようこそLALAローカリゼーションデモへ！"
```

#### 会話シーン
```
原文: "Hello! My name is Alex."
翻訳: "こんにちは！私はアレックスです。"
```

#### メニュー選択肢
```
原文: "Continue talking with friends"
翻訳: "友達と語り続けようよ！"
```

### 2. 文字エンコーディング

- ✅ 日本語文字が正しく表示される
- ✅ 文字化けがない
- ✅ フォントが適切に読める

### 3. 改行とレイアウト

- ✅ テキストボックス内に収まっている
- ✅ 改行が自然な位置で行われる
- ✅ 長文が途切れない

---

## トラブルシューティング

### 問題1: 日本語が表示されない

**原因**: 翻訳ブロックが正しく認識されていない

**確認事項**:
```bash
# script.rpyに翻訳ブロックがあるか確認
grep -A 2 "translate japanese" renpy/game/script.rpy

# POファイルに翻訳があるか確認
grep "msgstr" renpy/translations/japanese.po | head -5
```

**解決策**:
1. `insert_from_po.py` を再実行
2. Ren'Pyを再起動

### 問題2: 文字化けが発生

**原因**: エンコーディングの問題

**確認事項**:
```bash
# ファイルのエンコーディング確認
file renpy/game/script.rpy
# 出力例: script.rpy: Python script text executable, UTF-8 Unicode text
```

**解決策**:
- UTF-8エンコーディングであることを確認
- 必要に応じて再保存

### 問題3: 一部の翻訳が表示されない

**原因**: 翻訳文字列のミスマッチ

**確認事項**:
```python
# script.rpy内の翻訳ブロックを確認
# 以下のような形式になっているか
translate japanese strings:
    old "Hello! My name is Alex."
    new "こんにちは！私はアレックスです。"
```

**解決策**:
- `old` の文字列が元のスクリプトと完全一致しているか確認
- 余分な空白や改行がないか確認

---

## スクリーンショット撮影

### デモ用スクリーンショット

プレゼンや論文用にスクリーンショットを撮影：

```bash
# macOSのスクリーンショット機能
⌘ + Shift + 4  # 範囲選択
⌘ + Shift + 3  # 全画面
```

**推奨撮影箇所**:
1. タイトル画面（英語/日本語）
2. 会話シーン（キャラクター別）
3. メニュー選択画面
4. 設定画面（言語切り替え）

**保存先**: `docs/demo/screenshots/`

---

## デモ動画撮影

### QuickTime Player使用

1. **QuickTime Playerを開く**
2. **ファイル → 新規画面収録**
3. **Ren'Pyウィンドウを選択して録画開始**
4. **ゲームプレイ（5分程度）**:
   - タイトル画面表示
   - 言語切り替えデモ
   - 会話シーン（2-3シーン）
   - メニュー選択
   - エンディング
5. **録画停止して保存**

**保存先**: `docs/demo/videos/2025-11-06_lala_demo.mov`

### OBS Studio使用（オプション）

より高品質な録画が必要な場合：
```bash
brew install --cask obs
```

---

## 評価チェックリスト

実際のプレビューで以下を確認：

### 翻訳品質
- [ ] すべての文字列が翻訳されている
- [ ] 翻訳が自然で読みやすい
- [ ] キャラクター設定に合った口調
- [ ] 用語が統一されている

### 技術的品質
- [ ] 文字化けなし
- [ ] レイアウト崩れなし
- [ ] テキストボックスに収まっている
- [ ] 改行位置が適切

### ユーザビリティ
- [ ] 言語切り替えがスムーズ
- [ ] 設定が保存される
- [ ] ゲームが正常に進行

---

## プレビュー後の作業

### 1. 問題点の記録

問題があれば記録：
```markdown
# issues.md

## 翻訳問題
- [ ] キャラクターXの口調が統一されていない
- [ ] メニュー選択肢Yが長すぎる

## 技術問題
- [ ] 特定のシーンで文字が切れる
```

### 2. 修正と再テスト

必要に応じて：
```bash
# POファイル修正
vim renpy/translations/japanese.po

# 再挿入
python tools/insert_from_po.py

# 再プレビュー
renpy renpy/game
```

---

## 次のステップ

プレビュー完了後：

1. **スクリーンショット整理**
   - `docs/demo/screenshots/` に整理
   - 番号付けとキャプション追加

2. **デモ動画編集**
   - 不要部分をカット
   - 字幕追加（オプション）

3. **レポート更新**
   - `translation_quality_report.md` にスクリーンショット追加
   - 視覚的評価を記載

4. **論文・発表資料作成**
   - スクリーンショットを図として挿入
   - デモ動画をプレゼンで使用

---

**作成者**: LALA Development Team
**更新日**: 2025-11-06
**ステータス**: プレビュー可能
