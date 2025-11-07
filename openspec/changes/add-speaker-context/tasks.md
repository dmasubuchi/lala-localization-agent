# Implementation Tasks: Add Speaker Context

## 1. Code Implementation

### 1.1 Enhance extract_to_po.py
- [ ] 1.1.1 Add regex pattern to parse Ren'Py character dialogue syntax
  - Pattern: `^\s*([a-zA-Z_][a-zA-Z0-9_]*)\s+"(.+?)"` for `character "dialogue"`
  - Capture group 1: character name
  - Capture group 2: dialogue text
- [ ] 1.1.2 Add logic to detect narrator vs character dialogue
  - Narrator: Lines starting with `"` without character prefix
  - Character: Lines matching `character "dialogue"` pattern
- [ ] 1.1.3 Add speaker information to PO entry comments
  - Use `polib` entry.comment field
  - Format: `speaker: <character_name>` or `speaker: narrator`
- [ ] 1.1.4 Handle edge cases
  - Multi-line dialogue
  - Dialogue with string interpolation (e.g., `"Hello {player_name}!"`)
  - Nested quotes
- [ ] 1.1.5 Normalize character names to lowercase for consistency
  - Match against `characters.json` entries
  - Log warning if speaker not found in configuration

### 1.2 Update insert_from_po.py
- [ ] 1.2.1 Add code to read speaker comments from PO entries
  - Parse `entry.comment` field for `speaker:` metadata
  - Store speaker information (for future use in V2.0)
- [ ] 1.2.2 Maintain backward compatibility
  - Handle PO entries without speaker comments gracefully
  - No behavioral changes in V1.0 (future-proofing only)

### 1.3 Add Helper Functions
- [ ] 1.3.1 Create `parse_renpy_dialogue(line)` function
  - Input: Ren'Py script line
  - Output: (speaker, dialogue_text) tuple or None
- [ ] 1.3.2 Create `normalize_speaker_name(name, characters_config)` function
  - Input: Character name from script
  - Output: Normalized name matching `characters.json`
- [ ] 1.3.3 Create `is_narrator_line(line)` function
  - Input: Ren'Py script line
  - Output: Boolean (True if narrator, False if character)

## 2. Testing

### 2.1 Unit Tests
- [ ] 2.1.1 Test speaker extraction for protagonist dialogue
- [ ] 2.1.2 Test speaker extraction for friend dialogue
- [ ] 2.1.3 Test speaker extraction for elder dialogue
- [ ] 2.1.4 Test narrator line detection
- [ ] 2.1.5 Test edge case: multi-line dialogue
- [ ] 2.1.6 Test edge case: dialogue with string interpolation
- [ ] 2.1.7 Test edge case: unrecognized character name

### 2.2 Integration Tests
- [ ] 2.2.1 Extract from sample script.rpy with 4 characters
- [ ] 2.2.2 Verify PO file contains speaker comments for all strings
- [ ] 2.2.3 Verify speaker names match characters.json entries
- [ ] 2.2.4 Verify insertion tool handles PO file with speaker comments
- [ ] 2.2.5 Test re-extraction preserves existing translations

### 2.3 Manual Validation
- [ ] 2.3.1 Review generated PO file manually
  - Confirm each msgid has correct speaker comment
  - Check for missing or incorrect speaker assignments
- [ ] 2.3.2 Compare PO file with source script.rpy line-by-line
- [ ] 2.3.3 Verify backward compatibility with V1.0 orchestrator
  - Run orchestrator with speaker-enhanced PO file
  - Confirm no errors or regressions

## 3. Documentation

### 3.1 Code Comments
- [ ] 3.1.1 Add docstrings to new helper functions
- [ ] 3.1.2 Add inline comments explaining regex patterns
- [ ] 3.1.3 Document PO comment format in extract_to_po.py header

### 3.2 Update OpenSpec
- [ ] 3.2.1 Update `specs/extraction/spec.md` delta (MODIFIED requirements)
- [ ] 3.2.2 Verify spec includes speaker extraction scenarios

### 3.3 Usage Examples
- [ ] 3.3.1 Add example PO file snippet to proposal.md
- [ ] 3.3.2 Document expected PO comment format

## 4. Quality Assurance

### 4.1 Code Review
- [ ] 4.1.1 Review regex patterns for correctness and security
- [ ] 4.1.2 Review error handling for edge cases
- [ ] 4.1.3 Review backward compatibility measures

### 4.2 Performance Testing
- [ ] 4.2.1 Benchmark extraction time before/after changes
- [ ] 4.2.2 Verify performance impact is negligible (<100ms)

### 4.3 OpenSpec Validation
- [ ] 4.3.1 Run `openspec validate add-speaker-context --strict`
- [ ] 4.3.2 Fix any validation errors
- [ ] 4.3.3 Confirm all requirements have scenarios

## 5. Deployment

### 5.1 Pre-Deployment
- [ ] 5.1.1 Backup existing PO file
- [ ] 5.1.2 Commit changes to git feature branch
- [ ] 5.1.3 Create pull request for review

### 5.2 Deployment
- [ ] 5.2.1 Merge to main branch
- [ ] 5.2.2 Re-run extraction: `python tools/extract_to_po.py`
- [ ] 5.2.3 Verify speaker comments in generated PO file

### 5.3 Post-Deployment
- [ ] 5.3.1 Test full pipeline with enhanced PO file
- [ ] 5.3.2 Confirm V1.0 orchestrator continues to work (graceful degradation)
- [ ] 5.3.3 Archive change: `openspec archive add-speaker-context --yes`

## 6. Follow-Up

### 6.1 Prepare for Next Change
- [ ] 6.1.1 Document speaker metadata format for `refactor-agent-architecture` team
- [ ] 6.1.2 Provide sample PO file with speaker comments as reference
- [ ] 6.1.3 Update project.md with deployment status

### 6.2 Monitoring
- [ ] 6.2.1 Monitor for issues with speaker extraction accuracy
- [ ] 6.2.2 Collect feedback on PO comment format from translators (if applicable)
