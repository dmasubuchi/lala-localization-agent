# Ren'Py Screenshot Checklist (Manual)

**Date**: 2025-11-06
**Purpose**: Manual screenshot capture for paper/presentation
**Note**: Ren'Py is a desktop application and cannot be automated with Playwright

---

## Prerequisites

### 1. Ren'Py Installation

#### macOS (via Homebrew)
```bash
brew install --cask renpy
```

#### Manual Installation
1. Download from [Ren'Py official site](https://www.renpy.org/latest.html)
2. Copy to Applications folder
3. (Optional) Add to PATH for terminal access

---

## Launch Ren'Py Game

### Method 1: Command Line
```bash
# From project directory
renpy renpy/game

# Or full path
/Applications/renpy.app/Contents/MacOS/renpy /Users/matthew/work/lala-localization-agent/renpy/game
```

### Method 2: Ren'Py Launcher
```bash
# Open Ren'Py Launcher
open /Applications/renpy.app

# Then:
# 1. Select project: lala-localization-agent/renpy
# 2. Click "Launch Project"
```

---

## Screenshot Checklist

### Setup
- [ ] Launch Ren'Py game
- [ ] Open screenshot capture tool (macOS: ⌘ + Shift + 4)
- [ ] Create output directory: `docs/demo/screenshots/renpy/`

---

### English Version Screenshots

#### SC-01: Title Screen (English)
- [ ] Capture title screen showing:
  - "Welcome to LALA Localization Demo!"
  - "This is a sample visual novel to demonstrate the AI-powered translation pipeline."
- [ ] Save as: `renpy_01_title_en.png`

#### SC-02: Character Introduction (Alex)
- [ ] Advance to first dialogue
- [ ] Capture:
  - Character name: "Alex"
  - Dialogue: "Hello! My name is Alex."
  - "I'm so excited to be here!"
- [ ] Save as: `renpy_02_alex_en.png`

#### SC-03: Friend Dialogue (Sam)
- [ ] Continue to Sam's dialogue
- [ ] Capture:
  - Character name: "Sam"
  - Dialogue: "Hey Alex! Long time no see!"
  - "How have you been?"
- [ ] Save as: `renpy_03_sam_en.png`

#### SC-04: Professor Dialogue
- [ ] Continue to Professor's dialogue
- [ ] Capture:
  - Character name: "Professor"
  - Dialogue: "Excuse me, students."
  - "I hope I'm not interrupting your conversation."
- [ ] Save as: `renpy_04_professor_en.png`

#### SC-05: Menu Selection (English)
- [ ] Advance to menu screen
- [ ] Capture menu showing:
  - "What should Alex do next?"
  - "Continue talking with friends"
  - "Go to the library"
  - "Head home"
- [ ] Save as: `renpy_05_menu_en.png`

---

### Japanese Version Screenshots

#### SC-06: Language Settings
- [ ] Open settings/preferences menu
- [ ] Capture language selection screen
- [ ] Show "Language: Japanese" option
- [ ] Save as: `renpy_06_settings_language.png`

#### SC-07: Title Screen (Japanese)
- [ ] Switch to Japanese language
- [ ] Return to title screen
- [ ] Capture:
  - "ようこそLALAローカリゼーションデモへ！"
  - "これはAIを活用した翻訳パイプラインを示すためのサンプルビジュアルノベルです。"
- [ ] Save as: `renpy_07_title_ja.png`

#### SC-08: Character Introduction (Alex - Japanese)
- [ ] Advance to first dialogue
- [ ] Capture:
  - Character name: "Alex"
  - Dialogue: "こんにちは！私はアレックスです。"
  - "ここにいるのがとても楽しみなんです！"
- [ ] Save as: `renpy_08_alex_ja.png`

#### SC-09: Friend Dialogue (Sam - Japanese)
- [ ] Continue to Sam's dialogue
- [ ] Capture:
  - Character name: "Sam"
  - Dialogue: "アレックスさん！久しぶりですね！"
  - "お元気ですか？"
- [ ] Save as: `renpy_09_sam_ja.png`

#### SC-10: Professor Dialogue (Japanese)
- [ ] Continue to Professor's dialogue
- [ ] Capture:
  - Character name: "Professor"
  - Dialogue: "すみません、皆さん。"
  - "お邪魔していますか？"
- [ ] Save as: `renpy_10_professor_ja.png`

#### SC-11: Menu Selection (Japanese)
- [ ] Advance to menu screen
- [ ] Capture menu showing:
  - "アレックスは次に何をすればよいですか？"
  - "友達と語り続けようよ！"
  - "図書館に行きましょう"
  - "帰ってください"
- [ ] Save as: `renpy_11_menu_ja.png`

---

### Comparison Screenshots (Side-by-Side)

#### SC-12: Honorific Level Comparison
- [ ] Capture side-by-side comparison of:
  - Sam's dialogue (casual honorific)
  - Professor's dialogue (formal honorific)
- [ ] Annotate to highlight honorific differences
- [ ] Save as: `renpy_12_honorific_comparison.png`

#### SC-13: Emotional Expression Comparison
- [ ] Capture side-by-side comparison of:
  - Alex's excited dialogue (expressive emotion)
  - Narrator's calm text (subtle emotion)
- [ ] Annotate to highlight emotional tone differences
- [ ] Save as: `renpy_13_emotion_comparison.png`

---

## macOS Screenshot Tips

### Basic Capture
```
⌘ + Shift + 3  # Full screen
⌘ + Shift + 4  # Selected area
⌘ + Shift + 4 + Space  # Capture window
```

### Screenshot Settings
- Default save location: `~/Desktop`
- Move to project: `mv ~/Desktop/Screenshot*.png docs/demo/screenshots/renpy/`

### Recommended Settings
- Format: PNG (high quality)
- Resolution: Native (Retina)
- Show mouse cursor: No

---

## Post-Capture Tasks

### 1. Organize Files
```bash
cd /Users/matthew/work/lala-localization-agent/docs/demo/screenshots

# Create renpy subdirectory
mkdir -p renpy

# Move screenshots from Desktop
mv ~/Desktop/renpy_*.png renpy/

# Verify all files captured
ls -l renpy/
```

### 2. Verify Quality
- [ ] Check resolution (should be high-DPI for Retina)
- [ ] Check for text clarity (no blur)
- [ ] Check for UI elements visibility
- [ ] Check for consistent window size

### 3. Annotate (Optional)
- Use Preview.app or similar tool
- Add arrows, highlights, or text annotations
- Highlight key translation differences

### 4. Create Screenshot Index

Create `docs/demo/screenshots/renpy/INDEX.md`:
```markdown
# Ren'Py Screenshot Index

## English Version
- renpy_01_title_en.png - Title screen (English)
- renpy_02_alex_en.png - Alex introduction
- renpy_03_sam_en.png - Sam dialogue
- renpy_04_professor_en.png - Professor dialogue
- renpy_05_menu_en.png - Menu selection

## Japanese Version
- renpy_06_settings_language.png - Language settings
- renpy_07_title_ja.png - Title screen (Japanese)
- renpy_08_alex_ja.png - Alex introduction (Japanese)
- renpy_09_sam_ja.png - Sam dialogue (Japanese)
- renpy_10_professor_ja.png - Professor dialogue (Japanese)
- renpy_11_menu_ja.png - Menu selection (Japanese)

## Comparisons
- renpy_12_honorific_comparison.png - Honorific level comparison
- renpy_13_emotion_comparison.png - Emotional expression comparison
```

---

## Integration with Paper

### Figure Captions (Japanese Paper)

```markdown
図4: Ren'Pyタイトル画面（英語版）
図5: Ren'Pyタイトル画面（日本語版）
図6: キャラクター別の敬語レベル比較（Sam: カジュアル vs Professor: 丁寧）
図7: 感情表現の差異（Alex: 豊か vs Narrator: 控えめ）
```

### Figure Captions (English Paper)

```markdown
Figure 4: Ren'Py title screen (English version)
Figure 5: Ren'Py title screen (Japanese version)
Figure 6: Honorific level comparison by character (Sam: casual vs Professor: formal)
Figure 7: Emotional expression differences (Alex: expressive vs Narrator: subtle)
```

---

## Estimated Time

- **Setup**: 5 minutes
- **English Screenshots** (SC-01 to SC-05): 10 minutes
- **Japanese Screenshots** (SC-06 to SC-11): 10 minutes
- **Comparison Screenshots** (SC-12 to SC-13): 5 minutes
- **Post-processing**: 10 minutes
- **Total**: ~40 minutes

---

## Troubleshooting

### Issue: Japanese Not Displaying

**Solution**:
1. Check language is set to Japanese in settings
2. Restart Ren'Py game
3. Verify translations exist in `renpy/game/script.rpy`

### Issue: Screenshots Too Small

**Solution**:
1. Use ⌘ + Shift + 4 + Space to capture full window
2. Ren'Py will maintain Retina resolution
3. Do not resize after capture

### Issue: Text Blur in Screenshots

**Solution**:
1. Ensure Retina display is enabled
2. Capture at native resolution (no scaling)
3. Save as PNG format (not JPG)

---

## Checklist Completion

Once all screenshots are captured:

- [ ] All 13 screenshots captured
- [ ] Files organized in `docs/demo/screenshots/renpy/`
- [ ] Screenshot index created
- [ ] Quality verified (resolution, clarity)
- [ ] Ready for paper/presentation integration

---

**Next Steps**:
1. Review all screenshots
2. Select best captures for paper figures
3. Add annotations if needed
4. Insert into paper draft with captions

---

**Created**: 2025-11-06
**Status**: Ready for use
**Estimated completion time**: 40 minutes
