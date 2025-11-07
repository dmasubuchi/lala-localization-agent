# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**LALA (Localization Adaptive Language Agent)** is a **complete all-in-one PoC** for offline localization that integrates:
- **Ren'Py** game engine translation workflow
- **Weblate** (self-hosted Docker) for translation management - **included in this repository**
- **Multi-Agent LLM** system with 4 specialized agents (Honorific, Emotion, Culture, QA)
- **Google ADK** (Agent Development Kit) for orchestration
- **Ollama** for local LLM inference

**Key Design Principle**: Everything runs within this repository - no external services required. Weblate is fully containerized with PostgreSQL and Redis, all data persists in `./weblate/` directory.

Designed to run completely offline on MacBook M4 with 128GB RAM.

## Performance Targets & Acceptance Criteria

### Non-Functional Requirements
- **Processing Speed**: 1,000 sentences → under 8 minutes (M4 GPU), 2,000 words → under 30 minutes
- **Automation Rate**: 99.5% (minimal human intervention required)
- **Translation Accuracy**: 0% mistranslation rate (after human approval)
- **Network**: 100% offline operation (all models pre-downloaded)
- **Security**: Complete offline environment, no external data transmission

### Acceptance Criteria
- **AC-01**: All features must work with internet disconnected
- **AC-02**: 2,000-word translation completed within 30 minutes
- **AC-03**: Instruction update system can modify honorific/emotion settings dynamically
- **AC-04**: One-click revert functionality to restore original translations

## Environment

- **Python**: 3.11 (use venv for isolation)
- **Ollama**: Local LLM server (must be running via `ollama serve`)
- **Docker**: For Weblate container
- **Recommended Ollama Models**:
  - `qwen3:8b` - Honorific Agent (Japanese language)
  - `mistral:7b` - Emotion Agent (emotional expression)
  - `phi3:medium` - Culture Agent (lightweight)
  - `gemma:2b` - QA Agent (quality assurance)

## Common Commands

### Setup
```bash
# Create and activate virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Start Weblate container
docker-compose up -d

# Verify Ollama models
ollama list
```

### Docker Management
```bash
# Start all services (Weblate + PostgreSQL + Redis)
docker-compose up -d

# Check service status
docker-compose ps

# View logs
docker-compose logs -f weblate

# Stop all services
docker-compose down

# Stop and remove volumes (clean slate)
docker-compose down -v
```

### Running the Pipeline
```bash
# Full automated pipeline
bash run_pipeline.sh

# Individual steps
python tools/extract_to_po.py        # Extract strings from Ren'Py to PO file
python tools/auto_update.py "指示"    # Update instructions based on natural language
python adk/adk_orchestrator.py       # Run 4-agent ADK workflow
python tools/insert_from_po.py       # Insert translations back into Ren'Py
renpy renpy/game                     # Launch Ren'Py preview
```

### Testing Individual Components
```bash
# Test PO extraction
python tools/extract_to_po.py

# Test instruction updates
python tools/auto_update.py "敬語を控えめに"
python tools/auto_update.py "感情を抑えめに"
python tools/auto_update.py "文化用語を自然に"

# Access Weblate UI
open http://localhost:8080
```

## Architecture

### Self-Hosted Weblate Stack

This repository includes a complete Weblate setup via Docker Compose:

**Services**:
1. **weblate** - Main Weblate application (port 8080)
2. **weblate-database** - PostgreSQL 15 database
3. **weblate-cache** - Redis 7 cache

**Data Persistence**:
All data is stored within the repository:
- `./weblate/database/` - PostgreSQL data
- `./weblate/data/` - Weblate application data (projects, translations)
- `./weblate/cache/` - Redis cache data

**Configuration**:
- Admin credentials: `admin` / `admin`
- Web UI: http://localhost:8080
- API endpoint: http://localhost:8080/api/
- Fully offline - no external services or registration
- Optimized for M4 with 4 worker processes

**Important**: The first startup takes 2-3 minutes to initialize the database and create the admin user.

### Core Workflow
1. **Extract**: `tools/extract_to_po.py` parses `.rpy` files → generates `translations/japanese.po`
2. **Review**: Weblate web UI (localhost:8080) for human review
3. **Update**: `tools/auto_update.py` processes natural language instructions → updates JSON/YAML in `instructions/`
4. **Process**: `adk/adk_orchestrator.py` runs 4 parallel agents using Google ADK
5. **Insert**: `tools/insert_from_po.py` merges translations back into `.rpy` files
6. **Preview**: Ren'Py game engine displays results

### Agent System (ADK + Ollama)

The system uses Google ADK's `ParallelWorkflow` to coordinate 4 specialized agents:

1. **HonorificAgent** (`qwen3:8b`): Handles Japanese honorific/politeness levels
2. **EmotionAgent** (`mistral:7b`): Manages emotional tone and expression
3. **CultureAgent** (`phi3:medium`): Handles cultural localization decisions
4. **QAAgent** (`gemma:2b`): Quality assurance checks

**Implementation**: `adk/adk_orchestrator.py` (~200 lines)
- **Agent Architecture**: Each agent is a Python class with Ollama client
- **Workflow**: Agents run in parallel (simulated), each generating translation proposals
- **QA Selection**: QA agent evaluates all proposals and selects the best translation
- **Weblate Integration**: `WeblateToolSimulator` class handles PO file updates
- Each agent uses `ollama.chat()` to communicate with local Ollama models
- Configuration loaded from `instructions/` directory at runtime

### Instruction System

Three instruction files control agent behavior:

- **`instructions/global.txt`**: Global translation guidelines (plain text)
- **`instructions/characters.json`**: Per-character settings for honorific levels and emotion styles
- **`instructions/glossary.yaml`**: Cultural term mappings (e.g., "senpai" → "先輩" vs "senior")

The `auto_update.py` script parses natural language commands and modifies these files automatically.

## Directory Structure

```
lala-localization-agent/
├── renpy/                    # Ren'Py game project
│   ├── game/
│   │   ├── script.rpy       # Main script with translation blocks
│   │   └── tl/              # Translation data
│   └── translations/
│       └── japanese.po      # PO file (gettext format)
├── weblate/                 # Self-hosted Weblate data (Git-ignored)
│   ├── data/                # Weblate app data (projects, translations)
│   ├── cache/               # Redis cache data
│   ├── database/            # PostgreSQL database files
│   └── .gitkeep             # Ensures directory exists in Git
├── adk/
│   ├── adk_orchestrator.py  # ADK ParallelWorkflow + 4 agents
│   └── agents/              # (Optional) Individual agent modules
├── instructions/
│   ├── global.txt           # Global translation rules
│   ├── characters.json      # Per-character configuration
│   └── glossary.yaml        # Cultural term glossary
├── tools/
│   ├── extract_to_po.py     # .rpy → PO converter
│   ├── insert_from_po.py    # PO → .rpy merger
│   └── auto_update.py       # Natural language → instruction updater
├── docker-compose.yml       # Weblate stack (Weblate + PostgreSQL + Redis)
├── run_pipeline.sh          # Full automation script
├── requirements.txt         # Python dependencies
└── .gitignore               # Excludes Weblate data, venv, etc.
```

## Key Implementation Details

### Implementation Status
✅ **All core components implemented and ready to use**
- Tools: extract_to_po.py, insert_from_po.py, auto_update.py
- ADK: adk_orchestrator.py with 4-agent system
- Instructions: global.txt, characters.json, glossary.yaml
- Sample: renpy/game/script.rpy with test dialogue
- Pipeline: run_pipeline.sh automation script

### PO File Format
- Uses `polib` library for PO file manipulation
- `msgid`: Original English text
- `msgstr`: Japanese translation
- Metadata includes language tag (`ja`)
- Located at: `renpy/translations/japanese.po`

### Ren'Py Integration
- Translation blocks use `translate japanese strings:` syntax
- Regex pattern `"\s*(.+?)\s*"` extracts translatable strings
- Preserves formatting and variable substitutions (e.g., `{name}`)

### ADK Orchestration Details
- **Implementation**: `adk/adk_orchestrator.py` (~200 lines)
- **Agent Classes**: HonorificAgent, EmotionAgent, CultureAgent, QAAgent
- **Workflow**: Each agent generates a translation proposal independently
- **QA Selection**: QAAgent receives all proposals and selects the best one
- **Configuration**: Loads settings from `instructions/` directory at startup
- **Ollama Communication**: Uses `ollama.chat()` API for each model
- **Error Handling**: Graceful fallback if agents fail (continues with available translations)

### Instruction Update Logic
- Keyword detection: "敬語" → modify `honorific_level` in `characters.json`
- Keyword detection: "感情" → modify `emotion_style` in `characters.json`
- Keyword detection: "文化" → modify glossary entries in `glossary.yaml`
- Supports nested conditions (e.g., "控えめ" → "casual", default → "polite")

## Quick Start (First Time Setup)

### Prerequisites Check
```bash
# Verify installations
python3.11 --version
docker --version
ollama --version
```

## Deployment Steps (MacBook M4)

Follow these steps in order for initial setup:

1. **Install system dependencies**:
   ```bash
   brew install python@3.11 ollama docker
   ```

2. **Download Ollama models** (must be done before first run):
   ```bash
   ollama pull llama3-japanese:8b
   ollama pull mistral:7b
   ollama pull phi3:medium
   ollama pull gemma:2b
   ```

3. **Start Weblate container**:
   ```bash
   docker-compose up -d
   ```

4. **Setup Python virtual environment**:
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. **Test extraction** (verify sample data):
   ```bash
   python tools/extract_to_po.py
   # Should extract ~25 strings from sample script
   ```

6. **Run the full pipeline**:
   ```bash
   bash run_pipeline.sh
   # Follow interactive prompts
   ```

### First Run Expected Behavior
- Extraction: ~25 strings from sample Ren'Py script
- Weblate: Opens browser to http://localhost:8080 (admin/admin)
- ADK Orchestrator: Processes each string through 4 agents (~2-3 min for sample)
- Insertion: Updates script.rpy with Japanese translations
- Preview: Launch Ren'Py to see translated visual novel

## Development Notes

### Essential Practices
- **Always activate venv** before running Python scripts
- **Start Docker services first**: `docker-compose up -d` (wait 2-3 minutes on first run)
- **Ollama must be running** (`ollama serve`) before ADK orchestrator
- **Weblate credentials**: `admin` / `admin` (configured in docker-compose.yml)
- **Weblate URL**: http://localhost:8080

### Weblate Self-Hosting
- **All data stays local**: No external Weblate servers required
- **Three containers**: Weblate + PostgreSQL + Redis
- **Data persistence**: All files stored in `./weblate/` (Git-ignored)
- **Clean restart**: `docker-compose down -v && docker-compose up -d` (destroys all data)
- **Backup**: Simply copy `./weblate/` directory

### Performance & Debugging
- **Model downloads**: Large models (72b) require significant disk space (~40GB) and RAM
- **Testing**: Use small script.rpy samples before full translation runs
- **Debugging ADK**: Check Ollama logs if agents fail (usually connection issues)
- **Debugging Weblate**: `docker-compose logs -f weblate` to see real-time logs
- **Offline testing**: Disable network to verify complete offline operation

### Storage Management
- **Weblate data**: Can grow large with translation history (expect 1-5GB for PoC)
- **Ollama models**: 7B models ~4GB, 72B models ~40GB each
- **Recommended**: 100GB free disk space for comfortable development

## Testing Strategy

### Unit Tests
- Test each agent individually with sample strings
- Verify PO file extraction/insertion accuracy
- Validate instruction update JSON/YAML modifications

### Integration Tests
- Full pipeline test: PO → Weblate → ADK → .rpy
- Verify data flows correctly between all components
- Test Weblate API integration with agents

### Performance Tests
- 2,000-word translation within 30 minutes
- Memory usage stays within 128GB limit
- CPU/GPU utilization on M4 chip

### Offline Tests
- **Critical**: Disconnect network and run full pipeline
- Verify all Ollama models work without internet
- Ensure Weblate Docker container functions offline

## Target Timeline

Project designed for 2-week implementation with these milestones:
1. Basic setup + Docker (1-2 days)
2. Ren'Py integration (2-3 days)
3. ADK + 4-agent system (3-4 days)
4. Instruction update system (2 days)
5. Pipeline automation (1-2 days)
6. Documentation + demo (2-3 days)
