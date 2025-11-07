# Change: Add Speaker Context to Translation Pipeline

## Why

**Problem**: The current system loses speaker information when extracting dialogue from Ren'Py scripts, resulting in uniform translations that ignore character personality and relationships.

**Root Cause**: The extraction process (`extract_to_po.py`) only extracts the dialogue text itself, discarding the Ren'Py character definition that identifies who is speaking.

**Impact**:
- **Critical severity (10/10)**: System's primary value proposition—character-specific translation—is not achieved
- All 4 characters use the same honorific and emotion settings (Narrator's polite/expressive)
- Friend character incorrectly uses polite language instead of casual
- Elder character lacks sufficient formality (should be very_polite)
- Character personality distinctions are completely lost

**Example**:
```renpy
protagonist "I'm so excited to be here!"   # Should use: polite
friend "Hey Alex! Long time no see!"       # Should use: casual
elder "Excuse me, students."               # Should use: very_polite
```

Current PO file output (speaker information lost):
```po
msgid "I'm so excited to be here!"
msgstr ""  # No indication this is protagonist

msgid "Hey Alex! Long time no see!"
msgstr ""  # No indication this is friend
```

## What Changes

### 1. PO File Format Extension
Add speaker metadata as PO file comments:
```po
#. speaker: protagonist
#. scene_label: start
msgid "I'm so excited to be here!"
msgstr ""

#. speaker: friend
#. scene_label: start
msgid "Hey Alex! Long time no see!"
msgstr ""
```

### 2. Extraction Tool Enhancement
- **File**: `tools/extract_to_po.py`
- **Change**: Parse Ren'Py character dialogue syntax to extract speaker information
- **Pattern**: Recognize `character "dialogue"` syntax (e.g., `protagonist "Hello!"`)
- **Output**: Write speaker as PO comment using `#. speaker:` format

### 3. Insertion Tool Update
- **File**: `tools/insert_from_po.py`
- **Change**: Read speaker comments from PO file (no behavioral change, future-proofing)

### 4. Configuration Files
- **NO CHANGES** to `characters.json` or other configuration files
- Existing character settings will become usable once orchestrator is updated (separate change)

## Impact

### Affected Specs
- **extraction** (MODIFIED): Add speaker extraction requirement
- **agents** (NO CHANGE in this PR): Agent orchestration changes deferred to `refactor-agent-architecture`

### Affected Code
- **Primary**: `tools/extract_to_po.py` (~100 lines, significant refactor)
- **Secondary**: `tools/insert_from_po.py` (~20 lines, minor update for consistency)
- **Data format**: `renpy/translations/japanese.po` (add comments, backward compatible)

### Breaking Changes
- None: PO file comments are optional metadata, existing translations remain valid

### Backward Compatibility
- Existing PO files without speaker comments continue to work
- New speaker comments ignored by V1.0 orchestrator (graceful degradation)
- Full benefit realized only when combined with `refactor-agent-architecture` change

### Migration Path
1. Deploy `add-speaker-context` first (establishes data format)
2. Re-run extraction to generate speaker metadata in PO files
3. Deploy `refactor-agent-architecture` to utilize speaker information
4. Re-translate with character-specific settings

## Dependencies

### Required Before This Change
- None (can deploy immediately)

### Enables Future Changes
- **refactor-agent-architecture**: Requires speaker information in PO files to function
- **add-scene-context**: Will extend PO comments with scene labels and mood

## Performance Considerations

- Extraction time: Negligible impact (<100ms additional processing)
- PO file size: ~5-10% increase (metadata comments)
- Memory: No significant change

## Testing Strategy

### Unit Tests
- Test speaker extraction from Ren'Py character dialogue syntax
- Test PO comment generation
- Test backward compatibility with existing PO files

### Integration Tests
- Extract from sample script with 4 characters
- Verify PO file contains correct speaker comments for each string
- Verify insertion tool handles PO files with speaker comments

### Manual Validation
- Review generated PO file to confirm speaker metadata accuracy
- Compare with Ren'Py script to ensure speaker mapping is correct

## Risks

### Low Risk: Regex Pattern Failures
- **Risk**: Complex Ren'Py syntax (nested quotes, variables) may not parse correctly
- **Mitigation**: Use conservative regex patterns, fall back to "unknown" speaker if ambiguous

### Low Risk: Character Name Mismatches
- **Risk**: Character definition name in script may not match `characters.json` entries
- **Mitigation**: Log warnings for unrecognized speakers, use lowercase normalization

## Success Criteria

- [ ] All dialogue strings in extracted PO file have `#. speaker:` comment
- [ ] Speaker names match character definitions in `characters.json`
- [ ] Existing translations are preserved when re-extracting
- [ ] PO file validates with `openspec validate --strict`
