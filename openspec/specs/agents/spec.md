# Capability: AI Translation Agents

## Overview
The agents capability provides a multi-agent LLM system that generates Japanese translations with character-specific honorifics, emotional tone, and cultural adaptation.

## Requirements

### Requirement: Honorific Agent
The system SHALL provide a specialized agent that adjusts Japanese honorific levels based on character settings.

#### Scenario: Translate with polite honorifics
- **GIVEN** a configuration with `honorific_level: polite`
- **AND** an English string "Thank you for your help"
- **WHEN** HonorificAgent processes the string
- **THEN** the translation uses standard polite form (e.g., "ありがとうございます")

#### Scenario: Translate with casual honorifics
- **GIVEN** a configuration with `honorific_level: casual`
- **AND** an English string "Hey, long time no see!"
- **WHEN** HonorificAgent processes the string
- **THEN** the translation uses casual form (e.g., "おー、久しぶり！")

#### Scenario: Handle very formal speech
- **GIVEN** a configuration with `honorific_level: very_polite`
- **AND** an English string "I hope I'm not interrupting"
- **WHEN** HonorificAgent processes the string
- **THEN** the translation uses respectful keigo (e.g., "お邪魔でなければよいのですが")

### Requirement: Emotion Agent
The system SHALL provide an agent that adjusts emotional expression style in translations.

#### Scenario: Apply expressive emotion style
- **GIVEN** a configuration with `emotion_style: expressive`
- **AND** an English string "I'm so excited!"
- **WHEN** EmotionAgent processes the string
- **THEN** the translation includes emotional particles and exclamation (e.g., "すごくワクワクしてる！")

#### Scenario: Apply subtle emotion style
- **GIVEN** a configuration with `emotion_style: subtle`
- **AND** an English string "I'm quite pleased with the result"
- **WHEN** EmotionAgent processes the string
- **THEN** the translation uses understated expression (e.g., "結果には満足しています")

#### Scenario: Apply exaggerated emotion style
- **GIVEN** a configuration with `emotion_style: exaggerated`
- **AND** an English string "This is amazing!"
- **WHEN** EmotionAgent processes the string
- **THEN** the translation uses dramatic intensifiers (e.g., "これは超すごい！！！")

### Requirement: Culture Agent
The system SHALL provide an agent that applies cultural localization based on a glossary.

#### Scenario: Apply glossary term
- **GIVEN** a glossary entry mapping "senpai" to "先輩"
- **AND** an English string containing "my senpai"
- **WHEN** CultureAgent processes the string
- **THEN** the translation uses the glossary term "先輩"

#### Scenario: Handle cultural idioms
- **GIVEN** an English idiom "break the ice"
- **WHEN** CultureAgent processes the string
- **THEN** the translation adapts to Japanese cultural equivalent

#### Scenario: Preserve proper nouns
- **GIVEN** an English string with character name "Alex"
- **WHEN** CultureAgent processes the string
- **THEN** the name is preserved as-is or adapted based on glossary rules

### Requirement: QA Agent
The system SHALL provide a quality assurance agent that selects the best translation from multiple proposals.

#### Scenario: Select best translation from 3 proposals
- **GIVEN** 3 translation proposals from Honorific, Emotion, and Culture agents
- **AND** the original English string
- **WHEN** QA Agent evaluates the proposals
- **THEN** the QA Agent selects 1 translation that best matches the requirements
- **AND** the selected translation is written to the PO file

#### Scenario: Handle missing proposals gracefully
- **GIVEN** only 1 or 2 translation proposals (some agents failed)
- **WHEN** QA Agent evaluates the proposals
- **THEN** the QA Agent selects from available proposals without error

#### Scenario: Clean LLM output artifacts
- **GIVEN** a translation proposal containing `<think>` tags or thinking patterns
- **WHEN** QA Agent processes the proposal
- **THEN** thinking artifacts are removed from the final output

### Requirement: Configuration Loading
The system SHALL load agent configuration from instruction files at runtime.

#### Scenario: Load character settings
- **GIVEN** a `characters.json` file with honorific and emotion settings per character
- **WHEN** the orchestrator initializes
- **THEN** agent configurations include character-specific settings

#### Scenario: Load global guidelines
- **GIVEN** a `global.txt` file with translation rules
- **WHEN** the orchestrator initializes
- **THEN** agents receive global guidelines in their prompts

#### Scenario: Load glossary
- **GIVEN** a `glossary.yaml` file with term mappings
- **WHEN** the orchestrator initializes
- **THEN** Culture Agent has access to glossary terms

### Requirement: Retry Logic
The system SHALL implement exponential backoff retry for LLM API failures.

#### Scenario: Retry on connection failure
- **GIVEN** an Ollama connection error on first attempt
- **WHEN** an agent attempts translation
- **THEN** the agent retries with exponential backoff (1s, 2s, 4s)
- **AND** succeeds on subsequent attempt

#### Scenario: Fail gracefully after max retries
- **GIVEN** persistent Ollama connection failures
- **WHEN** an agent exceeds max retries (3)
- **THEN** the agent returns empty string without crashing
- **AND** the orchestrator continues with other strings

## Known Limitations (V1.0)

### CRITICAL: Uniform Settings Applied to All Strings
**Problem**: Configuration loading uses only the first character's settings for ALL translations.

**Root Cause** (adk_orchestrator.py:289-292):
```python
if chars:
    config['honorific_level'] = chars[0].get('honorific_level', 'polite')  # Only first character
    config['emotion_style'] = chars[0].get('emotion_style', 'expressive')
```

**Impact**:
- Friend character's dialogue uses Narrator's polite settings instead of casual
- Elder character's dialogue lacks sufficient formality (very_polite)
- All character personality distinctions are lost
- System's primary value proposition is not achieved

**Severity**: 10/10 (Critical architectural flaw)

**Example**:
```
Friend dialogue: "Hey Alex!" → "アレックスさん！" (polite, should be casual)
Elder dialogue: "Excuse me, students." → "すみません、皆さん。" (polite, should be very_polite)
```

**Planned Fix**: refactor-agent-architecture change in V2.0

### Limitation: No Speaker Parameter in Agent API
**Problem**: Agent methods do not accept speaker/character information.

**Current API**:
```python
def process(self, msgid: str, max_retries: int = 3) -> str:
    # No way to know who is speaking
```

**Impact**:
- Even if orchestrator knew the speaker, agents cannot use this information
- API redesign required to support character-specific translation

**Planned Fix**: refactor-agent-architecture change in V2.0

### Limitation: Simulated Parallel Processing
**Problem**: Agents run sequentially, not in true parallel.

**Current Implementation**: Agents called one after another in for-loop

**Impact**:
- Suboptimal performance (3x slower than true parallel)
- Does not utilize multi-core CPU effectively

**Planned Fix**: Python multiprocessing in Phase 2 of V2.0

## Implementation Details

### File Location
- **Orchestrator**: `adk/adk_orchestrator.py`
- **Agents**: Defined as classes within orchestrator (HonorificAgent, EmotionAgent, CultureAgent, QAAgent)

### Key Dependencies
- **ollama**: Python client for Ollama API
- **polib**: PO file manipulation
- **yaml**: Glossary file parsing

### LLM Models

**Development Phase (V2.0):**
- **gemma2:2b**: ALL agents (Honorific, Emotion, Culture, QA)
  - Single model for maximum development speed
  - Quality: 3.5-4.0/5.0 (sufficient for logic validation)
  - **NOT production-ready** - must upgrade before deployment

**Production Phase (V2.0):**
- **qwen2.5:7b**: Honorific + Emotion + Culture (unified Master Agent)
- **gemma2:9b**: QA Agent (evaluation and selection)
- **qwen3:4b**: Summary Agent (scene summarization)
  - Quality target: 4.7/5.0

**V1.0 (Deprecated):**
- **qwen3:8b**: HonorificAgent
- **qwen2.5:7b**: EmotionAgent
- **qwen3:4b**: CultureAgent
- **gemma2:9b**: QAAgent

### Performance

**Development Phase (gemma2:2b):**
- Single string: ~5 seconds (3 agents: Master + QA + Summary)
- 30-string demo: ~2.5 minutes
- 2,000 words: ~10 minutes
- Bottleneck: Sequential execution (parallel processing in V2.0 roadmap)

**Production Phase (qwen2.5:7b + gemma2:9b):**
- Single string: ~20 seconds (larger models)
- 30-string demo: ~10 minutes
- 2,000 words: ~25 minutes (within 30-minute target)
- Quality: 4.7/5.0 target

**V1.0 (Deprecated):**
- Single string: ~67 seconds (4 agents with model switching overhead)
- 30-string demo: ~30-35 minutes
- Inefficiency: Model switching overhead between 4 different models
