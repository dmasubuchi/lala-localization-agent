# LALA - Localization Adaptive Language Agent

**Complete All-in-One PoC for Offline Game Localization**

> "MacBook 1台で、世界を変える翻訳を。"

---

## Overview

**LALA** is a self-contained, fully offline localization system that integrates:

- **Ren'Py** game engine translation workflow
- **Self-hosted Weblate** (Docker: Weblate + PostgreSQL + Redis)
- **4-Agent LLM System** (Honorific, Emotion, Culture, QA)
- **Google ADK** orchestration with parallel workflows
- **Ollama** for local LLM inference

**Key Features**:
- ✅ 100% offline operation (no internet required after setup)
- ✅ 99.5% automation rate
- ✅ All services bundled in this repository
- ✅ Optimized for MacBook M4 128GB

---

## Quick Start

### Prerequisites

- macOS (tested on M4, compatible with Apple Silicon)
- Docker Desktop
- Homebrew

### Installation

```bash
# 1. Install system dependencies
brew install python@3.11 ollama docker

# 2. Download Ollama models (one-time, ~60GB total)
ollama pull llama3-japanese:8b
ollama pull mistral:7b
ollama pull phi3:medium
ollama pull gemma:2b

# 3. Clone this repository
git clone <your-repo-url>
cd lala-localization-agent

# 4. Setup Python environment
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 5. Start self-hosted Weblate stack
docker-compose up -d

# Wait 2-3 minutes for initialization, then access:
# http://localhost:8080 (admin / admin)
```

---

## Usage

### Full Pipeline

```bash
# Activate environment
source venv/bin/activate

# Run complete pipeline
bash run_pipeline.sh
```

### Manual Steps

```bash
# 1. Extract translations from Ren'Py
python tools/extract_to_po.py

# 2. Review in Weblate
open http://localhost:8080

# 3. Update instructions (natural language)
python tools/auto_update.py "敬語を控えめに"

# 4. Run 4-agent ADK workflow
python adk/adk_orchestrator.py

# 5. Insert translations back into Ren'Py
python tools/insert_from_po.py

# 6. Preview in Ren'Py
renpy renpy/game
```

---

## Architecture

### Self-Hosted Services

All services run locally via Docker Compose:

| Service | Port | Purpose |
|---------|------|---------|
| **Weblate** | 8080 | Translation management UI & API |
| **PostgreSQL** | (internal) | Weblate database |
| **Redis** | (internal) | Weblate cache |

**Data Location**: `./weblate/` (Git-ignored, backed up manually)

### 4-Agent System

| Agent | Model | Purpose |
|-------|-------|---------|
| **Honorific** | qwen3:8b | Japanese politeness levels |
| **Emotion** | mistral:7b | Emotional tone adjustment |
| **Culture** | phi3:medium | Cultural adaptation |
| **QA** | gemma:2b | Quality assurance |

Agents run in parallel via Google ADK and submit proposals to Weblate.

---

## Project Structure

```
lala-localization-agent/
├── docker-compose.yml        # Weblate + PostgreSQL + Redis
├── requirements.txt          # Python dependencies
├── .gitignore               # Excludes weblate/, venv/
├── CLAUDE.md                # Full technical documentation
│
├── weblate/                 # Self-hosted Weblate data (Git-ignored)
│   ├── data/
│   ├── cache/
│   └── database/
│
├── renpy/                   # Ren'Py game project
│   ├── game/script.rpy
│   └── translations/japanese.po
│
├── adk/                     # Google ADK orchestrator
│   └── adk_orchestrator.py
│
├── instructions/            # Agent configuration
│   ├── global.txt
│   ├── characters.json
│   └── glossary.yaml
│
└── tools/                   # Pipeline utilities
    ├── extract_to_po.py
    ├── insert_from_po.py
    └── auto_update.py
```

---

## Performance Targets

- **Speed**: 1,000 sentences in under 8 minutes
- **Scale**: 2,000 words in under 30 minutes
- **Automation**: 99.5% (minimal human intervention)
- **Accuracy**: 0% mistranslation rate (after human review)

---

## Offline Operation

**LALA is designed for 100% offline use:**

1. Download Ollama models before disconnecting internet
2. All Weblate data stored locally in `./weblate/`
3. No external API calls (Gemini, OpenAI, etc.)

**Test offline mode**:
```bash
# Disconnect WiFi, then:
docker-compose up -d
source venv/bin/activate
bash run_pipeline.sh
```

---

## Development

See [CLAUDE.md](CLAUDE.md) for comprehensive technical documentation including:
- Detailed architecture and data flows
- Agent system implementation details
- Weblate API integration patterns
- Testing strategies
- Deployment procedures

---

## Troubleshooting

### Weblate won't start
```bash
# Check logs
docker-compose logs -f weblate

# Clean restart (WARNING: destroys all data)
docker-compose down -v
docker-compose up -d
```

### Ollama connection errors
```bash
# Ensure Ollama is running
ollama serve

# Verify models are available
ollama list
```

### Out of disk space
- Ollama models: ~60GB (7B models ~4GB, 72B models ~40GB each)
- Weblate data: ~1-5GB (grows with translation history)
- Recommended: 100GB free space

---

## License

MIT License

---

## Acknowledgments

- **Ren'Py**: Visual novel engine
- **Weblate**: Open-source translation platform
- **Ollama**: Local LLM inference
- **Google ADK**: Agent orchestration framework

---

**"LALA で、ローカライズを歌うように。"**
