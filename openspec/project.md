# Project Context: LALA (Localization Adaptive Language Agent)

## Purpose

LALA is a **complete all-in-one PoC** for offline game localization that integrates AI-powered translation with multi-agent architecture. The system is designed to translate visual novel games (Ren'Py) with character-specific personality adaptation while running entirely offline on a MacBook M4.

**Primary Goals:**
- Translate visual novel dialogue with character-specific honorifics and emotion styles
- Maintain cultural context and terminology consistency through specialized agents
- Provide human-reviewable translation workflow via Weblate integration
- Achieve 2,000-word translation in under 30 minutes on M4 hardware
- Operate 100% offline without external API dependencies

**Current Status:** V1.0 (Production PoC with known architectural limitations)

## Tech Stack

### Core Technologies
- **Python 3.11** - Primary language (use venv for isolation)
- **Ren'Py 8.4.1** - Visual novel game engine with gettext-based translation system
- **Ollama** - Local LLM inference server (must run via `ollama serve`)
- **Docker / Docker Compose** - Containerization for Weblate stack

### LLM Models (Ollama)

**Development Phase (V2.0 - High-Speed Logic Validation):**
- `gemma2:2b` - **ALL agents** (Master, QA, Summary) - Single model for maximum speed
  - **Purpose**: Rapid development and logic verification
  - **Size**: 1.6GB (single model shared across all agents)
  - **Speed**: ~5 seconds per string (3 agents combined)
  - **Quality**: Practical level (3.5-4.0/5.0) - **NOT production-ready**
  - **Critical**: MUST upgrade to production models before deployment

**Production Phase (V2.0 - Quality Target: 4.7/5.0):**
- `qwen2.5:7b` - Master Agent (unified translation with honorific/emotion/culture context)
- `gemma2:9b` - QA/Style Agent (evaluation and selection)
- `qwen3:4b` - Summary Agent (scene summarization)

**V1.0 Models (Deprecated - Inefficient Architecture):**
- `qwen3:8b` - Honorific Agent (replaced by Master Agent)
- `qwen2.5:7b` - Emotion Agent (replaced by Master Agent)
- `qwen3:4b` - Culture Agent (now used for Summary Agent)
- `gemma2:9b` - QA Agent (retained with enhanced role)

### Data & Storage
- **polib** - PO (Portable Object) file manipulation for gettext format
- **Weblate (Docker)** - Self-hosted translation management system
  - **PostgreSQL 15** - Weblate database backend
  - **Redis 7** - Weblate cache layer
- **YAML / JSON** - Configuration files (instructions/, characters.json, glossary.yaml)

### Infrastructure
- **Git** - Version control (GitHub: dmasubuchi/lala-localization-agent)
- **MacBook M4 (128GB RAM)** - Target development/deployment platform

## Project Conventions

### Code Style
- **PEP 8** for Python code (use 4-space indentation)
- **Type hints** encouraged for function signatures
- **Docstrings** required for public functions and classes
- **Error handling**: Use try-except with specific exceptions, exponential backoff for LLM retries

### Architecture Patterns

#### Multi-Agent LLM System
- **4 specialized agents**: Honorific, Emotion, Culture, QA
- **Parallel workflow** (simulated): Each translation agent generates independent proposals
- **QA selection**: QA Agent evaluates 3 proposals and selects best translation
- **Configuration-driven**: Agents load settings from `instructions/` directory at runtime

#### Data Flow Pattern
```
Ren'Py script.rpy → extract_to_po.py → PO file → Weblate (optional) →
ADK Orchestrator (4 agents) → PO file (updated) → insert_from_po.py →
Ren'Py tl/japanese/script.rpy → Game preview
```

#### File Organization
```
lala-localization-agent/
├── renpy/                    # Ren'Py game project
│   ├── game/
│   │   ├── script.rpy       # Main script (English)
│   │   ├── tl/japanese/     # Japanese translation blocks
│   │   ├── fonts/           # Project-specific fonts (NotoSansJP.ttf)
│   │   ├── gui.rpy          # Font and UI configuration
│   │   └── options.rpy      # Game metadata
│   └── translations/
│       └── japanese.po      # PO file (gettext format)
├── adk/
│   └── adk_orchestrator.py  # 4-agent system coordinator
├── tools/
│   ├── extract_to_po.py     # Ren'Py → PO converter
│   ├── insert_from_po.py    # PO → Ren'Py merger
│   └── auto_update.py       # Natural language → instruction updater
├── instructions/
│   ├── global.txt           # Global translation rules
│   ├── characters.json      # Per-character settings (honorific, emotion)
│   └── glossary.yaml        # Cultural term glossary
└── weblate/                 # Self-hosted Weblate data (Git-ignored)
```

### Testing Strategy
- **Unit tests**: Test individual agents with sample strings
- **Integration tests**: Full pipeline (PO → Weblate → ADK → .rpy)
- **Offline tests**: **Critical** - Disconnect network and run full pipeline
- **Performance tests**: 2,000-word translation within 30 minutes on M4

### Git Workflow
- **Main branch**: Stable V1.0 code
- **Force push used initially**: `git push -f origin main` (for initial setup)
- **Feature branches**: For V2.0 development (v2-speaker-context, v2-ui, etc.)
- **Commit convention**: Descriptive messages with context (no strict format enforced)

## Domain Context

### Game Localization
- **Visual novels**: Story-driven games with dialogue, choices, and character interactions
- **Character personality**: Each character has unique speech patterns, honorific levels, and emotion styles
- **Scene context**: Dialogue must fit the narrative context (climax, comedy, drama)
- **Cultural adaptation**: Terms like "senpai", "sensei" require localization decisions

### Japanese Honorifics & Emotion Styles
- **Honorific levels**: `casual`, `polite`, `very_polite`, `very_formal`
- **Emotion styles**: `subtle`, `expressive`, `exaggerated`
- **Character relationships**: Friends use casual, elders use formal, protagonists use polite

### Ren'Py Translation System
- **Translation blocks**: Use `translate japanese strings:` syntax in `tl/japanese/script.rpy`
- **Language selection**: Implemented via `splashscreen` label with menu
- **Font requirements**: Japanese text requires explicit font configuration in `gui.rpy`
- **Style system**: Multiple layers (default, button_text, menu_button_text, etc.) require explicit font overrides

## Important Constraints

### Technical Constraints
- **100% offline operation**: No internet dependency (all models pre-downloaded)
- **Memory limit**: 128GB RAM on M4 (manage model sizes accordingly)
- **Performance target**: 2,000 words in under 30 minutes
- **Font display**: Japanese text rendering requires project-relative fonts (system fonts cause access issues)

### Business Constraints
- **Automation rate**: 99.5% (minimal human intervention)
- **Translation accuracy**: 0% mistranslation rate after human approval
- **Cost**: Zero operational cost (no external APIs)

### Regulatory Constraints
- **Data privacy**: All data stays local (no external transmission)
- **Licensing**: Ren'Py SDK under LGPL, fonts under OFL (Open Font License)

## Known Architectural Limitations (V1.0)

### CRITICAL: Speaker Information Loss
**Problem**: Translation system ignores character identity and relationships.

**Root Causes:**
1. **Configuration loading flaw** (adk_orchestrator.py:289-292): Only uses first character's settings
2. **Agent API limitation**: No `speaker` parameter in `process(msgid)` method
3. **Data flow gap**: PO file format doesn't preserve speaker information from Ren'Py script

**Impact:**
- All characters use uniform honorific/emotion settings (Narrator's settings)
- Friend character uses polite language instead of casual
- Elder character lacks sufficient formality
- Character personality completely lost

**Severity**: 10/10 (Critical) - System's primary value proposition is not achieved

### Font Rendering Issues
**Problem**: Japanese text displays as tofu (□) despite multiple font configuration attempts.

**Attempted Solutions:**
1. System font absolute path - Failed (permissions/access)
2. Project-relative Noto Sans JP - Failed (style system not overridden)
3. Style overrides with `init python` - Status: Unverified

**Status**: Ongoing issue requiring further investigation

### Translation Quality Issues
**Problem**: 22 translation errors identified, including:
- Inconsistent honorifics (Friend using formal language)
- Wrong tense (past instead of present perfect)
- Unnatural phrasing (menu commands as imperative form)

**Status**: Fixed version created (`japanese_fixed.po`) but not yet applied

## External Dependencies

### Key Services
- **GitHub**: Source code repository (https://github.com/dmasubuchi/lala-localization-agent)
- **Ollama**: Local LLM server (must be running: `ollama serve`)
- **Docker**: Weblate containerization (3 services: Weblate + PostgreSQL + Redis)

### External APIs (None)
- **No external API calls**: System is 100% self-contained

### Critical Files
- **Ren'Py SDK**: `/Applications/renpy-8.4.1-sdk/` (installation path)
- **Ollama models**: Pre-downloaded via `ollama pull <model-name>`
- **Noto Sans JP font**: `renpy/game/fonts/NotoSansJP.ttf` (9.1MB variable font)

## V2.0 Migration Path

### Planned Improvements (OpenSpec Changes)
1. **add-speaker-context**: Restore speaker information in PO files and agent processing
2. **refactor-agent-architecture**: Enable character-specific translation with dynamic settings
   - **Phase 1 (Development)**: Use `gemma2:2b` for all agents (rapid iteration)
   - **Phase 2 (Production)**: Upgrade to `qwen2.5:7b` + `gemma2:9b` (quality target)
3. **add-postgresql-backend**: Introduce database for scene context and string metadata
4. **add-review-ui**: Build React/Ren'Py integrated review UI for visual translation review
5. **add-scene-context**: Implement scene summarization and context-aware translation

### Backward Compatibility
- V1.0 code will be preserved in git history
- Gradual migration: Each OpenSpec change is independently deployable
- Rollback capability: Each change can be reverted if issues arise

### Model Migration Strategy
**Critical**: Development and production use different model configurations

| Phase | Models | Quality | Speed | Purpose |
|-------|--------|---------|-------|---------|
| **Development** | `gemma2:2b` (all agents) | 3.5-4.0/5.0 | 5s/string | Logic validation, rapid iteration |
| **Staging** | `qwen2.5:7b` + `gemma2:9b` | 4.5-4.7/5.0 | 20s/string | Pre-production quality testing |
| **Production** | `qwen2.5:7b` + `gemma2:9b` | 4.7/5.0 | 20s/string | Final deployment |

**Deployment Checklist:**
- [ ] All unit tests pass with development models
- [ ] All integration tests pass with development models
- [ ] **MANDATORY**: Upgrade to production models (`qwen2.5:7b`, `gemma2:9b`)
- [ ] Re-run full translation pipeline with production models
- [ ] Verify translation quality meets 4.7/5.0 target
- [ ] Human review of sample translations (minimum 10% coverage)
- [ ] Approve for production deployment

## Development Environment Setup

### Prerequisites
```bash
# Verify installations
python3.11 --version
docker --version
ollama --version
```

### Initial Setup

**For Development Phase (V2.0 - Rapid Iteration):**
```bash
# 1. Download lightweight development model (1.6GB only)
ollama pull gemma2:2b

# Optional: Remove old V1.0 models to save disk space
ollama rm qwen3:8b
ollama rm qwen2.5:7b
ollama rm gemma2:9b

# 2. Start Weblate (first run takes 2-3 minutes)
docker-compose up -d

# 3. Setup Python environment
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# 4. Launch Ren'Py (macOS security bypass if needed)
xattr -dr com.apple.quarantine /Applications/renpy-8.4.1-sdk/
/Applications/renpy-8.4.1-sdk/renpy.sh renpy/game
```

**For Production Phase (Before Deployment):**
```bash
# 1. Download production-quality models (12GB total)
ollama pull qwen2.5:7b      # Master Agent
ollama pull gemma2:9b       # QA Agent
ollama pull qwen3:4b        # Summary Agent

# 2. Update orchestrator configuration
# Edit adk/adk_orchestrator.py:
# - HonorificAgent.model = "qwen2.5:7b"    (was "gemma2:2b")
# - EmotionAgent.model = "qwen2.5:7b"      (was "gemma2:2b")
# - CultureAgent.model = "qwen3:4b"        (was "gemma2:2b")
# - QAAgent.model = "gemma2:9b"            (was "gemma2:2b")

# 3. Re-run translation with production models
python adk/adk_orchestrator.py

# 4. Verify quality meets 4.7/5.0 target before deployment
```

### Common Commands
```bash
# Extract translations
python tools/extract_to_po.py

# Run ADK orchestrator
python adk/adk_orchestrator.py

# Insert translations
python tools/insert_from_po.py

# Full pipeline
bash run_pipeline.sh

# Access Weblate UI
open http://localhost:8080
# Credentials: admin / admin
```

## Performance Considerations

### Development Phase Performance (V2.0 with gemma2:2b)

**Model Download Size:**
- `gemma2:2b`: 1.6GB only
- **Total disk space**: 1.6GB (87% reduction from V1.0)

**Runtime Performance (M4 MacBook):**
- Single string: ~5 seconds (3 agents: Master + QA + Summary)
- 30-string demo: ~2.5 minutes
- **2,000 words**: ~10 minutes (67% faster than 30-minute target)

**Memory Usage:**
- Ollama (single model): ~2GB
- Python orchestrator: ~500MB
- Docker Weblate stack: ~2GB
- **Total peak**: ~5GB RAM (96% reduction from V1.0)

**Quality:**
- Translation quality: 3.5-4.0/5.0 (practical for development)
- **NOT suitable for production deployment**

### Production Phase Performance (V2.0 with qwen2.5:7b + gemma2:9b)

**Model Download Sizes:**
- qwen2.5:7b: ~4.4GB
- gemma2:9b: ~5.4GB
- qwen3:4b: ~2.4GB
- **Total**: ~12GB disk space (29% reduction from V1.0)

**Runtime Performance (M4 MacBook):**
- Single string: ~20 seconds (3 agents with larger models)
- 30-string demo: ~10 minutes
- **2,000 words**: ~25 minutes (17% faster than target, within goal)

**Memory Usage:**
- Ollama models: ~6-8GB (2 models loaded)
- Python orchestrator: ~500MB
- Docker Weblate stack: ~2GB
- **Total peak**: ~11GB RAM (45% reduction from V1.0)

**Quality:**
- Translation quality: **4.7/5.0 target** (production-ready)
- Character-specific adaptation: Full support
- Scene context awareness: Full support

### V1.0 Performance (Deprecated - Reference Only)
- Single string: ~67 seconds (4 agents with model switching overhead)
- 30-string demo: ~30-35 minutes
- Memory: ~15-20GB RAM
- Disk: ~17GB models

## Documentation

### Key Documentation Files
- `README.md` - Project overview and quick start
- `CLAUDE.md` - AI assistant instructions (this file is synced with openspec/project.md)
- `EVALUATION.md` - Critical analysis of V1.0 architecture flaws
- `IMPROVEMENTS.md` - Detailed V2.0 improvement proposals
- `openspec/AGENTS.md` - OpenSpec workflow instructions

### Learning Resources
- Ren'Py Documentation: https://www.renpy.org/doc/html/
- Ollama Documentation: https://ollama.ai/
- Weblate Documentation: https://docs.weblate.org/
- Google ADK: https://github.com/google/adk
