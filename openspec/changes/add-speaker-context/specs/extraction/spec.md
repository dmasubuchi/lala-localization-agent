# Spec Delta: String Extraction (add-speaker-context)

## ADDED Requirements

### Requirement: Speaker Information Extraction
The system SHALL extract speaker identity from Ren'Py character dialogue and preserve it in PO file comments.

#### Scenario: Extract character dialogue with speaker metadata
- **GIVEN** a Ren'Py script line `protagonist "Hello! My name is Alex."`
- **WHEN** extract_to_po.py is executed
- **THEN** the PO file contains:
  - msgid: "Hello! My name is Alex."
  - comment: "speaker: protagonist"

#### Scenario: Extract narrator dialogue with speaker metadata
- **GIVEN** a Ren'Py script line `"Welcome to LALA Localization Demo!"`
- **WHEN** extract_to_po.py is executed
- **THEN** the PO file contains:
  - msgid: "Welcome to LALA Localization Demo!"
  - comment: "speaker: narrator"

#### Scenario: Extract friend character dialogue
- **GIVEN** a Ren'Py script line `friend "Hey Alex! Long time no see!"`
- **WHEN** extract_to_po.py is executed
- **THEN** the PO file contains:
  - msgid: "Hey Alex! Long time no see!"
  - comment: "speaker: friend"

#### Scenario: Extract elder character dialogue
- **GIVEN** a Ren'Py script line `elder "Excuse me, students."`
- **WHEN** extract_to_po.py is executed
- **THEN** the PO file contains:
  - msgid: "Excuse me, students."
  - comment: "speaker: elder"

### Requirement: Speaker Name Normalization
The system SHALL normalize speaker names to match character configuration entries.

#### Scenario: Normalize character name to lowercase
- **GIVEN** Ren'Py script uses `Protagonist` (capitalized)
- **AND** characters.json defines "Protagonist" with settings
- **WHEN** speaker name is extracted
- **THEN** speaker comment uses normalized name matching characters.json

#### Scenario: Handle unrecognized speaker names
- **GIVEN** Ren'Py script uses character name "Unknown"
- **AND** "Unknown" is not defined in characters.json
- **WHEN** speaker name is extracted
- **THEN** speaker comment is still added as "speaker: unknown"
- **AND** a warning is logged

### Requirement: Multi-line Dialogue Support
The system SHALL correctly extract speaker information from multi-line dialogue blocks.

#### Scenario: Extract multi-line character dialogue
- **GIVEN** a Ren'Py multi-line dialogue block:
  ```renpy
  protagonist """
  This is a longer dialogue
  that spans multiple lines.
  """
  ```
- **WHEN** extract_to_po.py is executed
- **THEN** speaker comment is "speaker: protagonist"
- **AND** msgid contains the full multi-line text

## MODIFIED Requirements

### Requirement: PO File Generation
The system SHALL generate valid gettext PO files from extracted strings **with speaker metadata in comments**.

#### Scenario: Create PO file with metadata
- **GIVEN** extracted strings from Ren'Py script with speaker information
- **WHEN** PO file is generated
- **THEN** the PO file includes proper metadata headers (Project-Id-Version, Language, Content-Type)
- **AND** each entry has a `#. speaker:` comment

#### Scenario: Preserve string uniqueness
- **GIVEN** multiple instances of the same dialogue text spoken by different characters
- **WHEN** PO file is generated
- **THEN** each unique string appears only once as a msgid entry
- **AND** the first speaker encountered is recorded in the comment

#### Scenario: Initialize empty translations
- **GIVEN** extracted English strings with speaker metadata
- **WHEN** PO file is generated
- **THEN** each msgid has an empty msgstr field for translation input
- **AND** speaker metadata is preserved in comments

### Requirement: Incremental Extraction
The system SHALL preserve existing translations **and speaker metadata** when re-extracting strings.

#### Scenario: Update PO file with new strings
- **GIVEN** an existing PO file with translations and speaker comments
- **AND** new dialogue added to Ren'Py script
- **WHEN** extract_to_po.py is executed
- **THEN** existing translations are preserved
- **AND** existing speaker comments are preserved
- **AND** new strings are added with speaker comments and empty msgstr

#### Scenario: Update speaker metadata for existing strings
- **GIVEN** an existing PO file with old speaker metadata
- **AND** Ren'Py script updated with different speaker for same dialogue
- **WHEN** extract_to_po.py is executed
- **THEN** speaker comment is updated to reflect new speaker
- **AND** existing translation is preserved

## Implementation Notes

### PO Comment Format
Speaker information is stored in PO entry comments using the format:
```
#. speaker: <character_name>
```

Example PO entry:
```po
#. speaker: protagonist
msgid "I'm so excited to be here!"
msgstr "ここにいるのがとても楽しみなんです！"
```

### Ren'Py Dialogue Patterns
The extraction tool recognizes these Ren'Py dialogue patterns:

**Character dialogue:**
```renpy
character "dialogue text"
```

**Narrator dialogue:**
```renpy
"narrator text"
```

**Menu choices:** (treated as narrator)
```renpy
menu:
    "Choice 1":
        pass
```

### Backward Compatibility
- PO files without speaker comments continue to work with V1.0 orchestrator
- Speaker comments are ignored by V1.0 agents (no behavioral change)
- Full utilization requires `refactor-agent-architecture` change

### Edge Cases Handled
1. **String interpolation**: `"Hello {player_name}!"` - preserved as-is
2. **Escaped quotes**: `"He said \"hello\""` - handled by polib
3. **Empty speaker**: If pattern match fails, default to "unknown"
4. **Duplicate dialogue**: First speaker wins if same text spoken by multiple characters

### Dependencies
- **polib**: For PO entry comment manipulation
- **re (regex)**: For Ren'Py syntax parsing
- **characters.json**: For speaker name validation (optional)

### Performance Impact
- Extraction time increase: <100ms for typical scripts
- PO file size increase: ~5-10% (metadata comments)
- No impact on translation time (V1.0 ignores comments)
