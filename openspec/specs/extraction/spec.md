# Capability: String Extraction

## Overview
The extraction capability extracts translatable strings from Ren'Py visual novel scripts and generates PO (Portable Object) files for translation management.

## Requirements

### Requirement: Ren'Py Script Parsing
The system SHALL parse Ren'Py script files (.rpy) to identify translatable dialogue strings.

#### Scenario: Extract character dialogue
- **GIVEN** a Ren'Py script with character dialogue (`protagonist "Hello!"`)
- **WHEN** extract_to_po.py is executed
- **THEN** the dialogue text "Hello!" is added to the PO file as a msgid entry

#### Scenario: Extract narrator text
- **GIVEN** a Ren'Py script with narrator text (`"Welcome to the game"`)
- **WHEN** extract_to_po.py is executed
- **THEN** the narrator text is extracted and added to the PO file

#### Scenario: Extract menu choices
- **GIVEN** a Ren'Py script with menu choices (`"Continue talking with friends"`)
- **WHEN** extract_to_po.py is executed
- **THEN** the menu choice text is extracted as a translatable string

### Requirement: PO File Generation
The system SHALL generate valid gettext PO files from extracted strings.

#### Scenario: Create PO file with metadata
- **GIVEN** extracted strings from Ren'Py script
- **WHEN** PO file is generated
- **THEN** the PO file includes proper metadata headers (Project-Id-Version, Language, Content-Type)

#### Scenario: Preserve string uniqueness
- **GIVEN** multiple instances of the same dialogue text
- **WHEN** PO file is generated
- **THEN** each unique string appears only once as a msgid entry

#### Scenario: Initialize empty translations
- **GIVEN** extracted English strings
- **WHEN** PO file is generated
- **THEN** each msgid has an empty msgstr field for translation input

### Requirement: Incremental Extraction
The system SHALL preserve existing translations when re-extracting strings.

#### Scenario: Update PO file with new strings
- **GIVEN** an existing PO file with translations
- **AND** new dialogue added to Ren'Py script
- **WHEN** extract_to_po.py is executed
- **THEN** existing translations are preserved
- **AND** new strings are added with empty msgstr

#### Scenario: Remove obsolete strings
- **GIVEN** an existing PO file
- **AND** dialogue removed from Ren'Py script
- **WHEN** extract_to_po.py is executed
- **THEN** removed strings are marked as obsolete or removed from PO file

## Known Limitations (V1.0)

### Limitation: Speaker Information Loss
**Problem**: The extraction process does not preserve speaker identity from Ren'Py character definitions.

**Impact**:
- PO file contains only the dialogue text, not who speaks it
- Translation agents cannot differentiate between characters
- Character-specific translation settings cannot be applied

**Example**:
```renpy
protagonist "I'm so excited to be here!"  # Speaker: protagonist
friend "Hey Alex! Long time no see!"      # Speaker: friend
```

Both lines become simple msgid entries without speaker context:
```po
msgid "I'm so excited to be here!"
msgstr ""

msgid "Hey Alex! Long time no see!"
msgstr ""
```

**Workaround**: None in V1.0. Planned fix in V2.0 via add-speaker-context change.

### Limitation: Scene Context Loss
**Problem**: Extraction does not capture scene labels, emotional states, or visual context.

**Impact**:
- Translators lack context about where dialogue appears
- Scene-appropriate tone cannot be automatically applied
- Narrative flow information is lost

**Planned Fix**: add-scene-context change in V2.0

## Implementation Details

### File Location
- **Script**: `tools/extract_to_po.py`
- **Input**: `renpy/game/script.rpy`
- **Output**: `renpy/translations/japanese.po`

### Key Dependencies
- **polib**: PO file manipulation library
- **re (regex)**: Pattern matching for Ren'Py syntax

### Extraction Pattern
The script uses regex to match Ren'Py dialogue syntax:
```python
pattern = r'"\s*(.+?)\s*"'  # Matches quoted strings
```

### Performance
- Extraction speed: ~instant for typical visual novel scripts (<1000 strings)
- File size: ~50KB for 30-string demo, scales linearly
