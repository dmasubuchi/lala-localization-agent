#!/bin/bash
#
# LALA Pipeline Automation Script
# Runs the complete localization workflow from Ren'Py to Weblate and back
#

set -e  # Exit on error

echo "🎭 LALA - Localization Adaptive Language Agent"
echo "================================================"
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if venv is activated
if [[ -z "$VIRTUAL_ENV" ]]; then
    echo -e "${YELLOW}⚠️  Virtual environment not activated${NC}"
    echo "Run: source venv/bin/activate"
    exit 1
fi

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo -e "${YELLOW}⚠️  Docker is not running${NC}"
    echo "Please start Docker Desktop"
    exit 1
fi

# Check if Weblate is running
if ! docker-compose ps | grep -q "lala-weblate.*Up"; then
    echo -e "${YELLOW}⚠️  Weblate is not running${NC}"
    echo "Starting Weblate stack..."
    docker-compose up -d
    echo "Waiting 30 seconds for Weblate to initialize..."
    sleep 30
fi

echo -e "${BLUE}Step 1/6:${NC} Extracting strings from Ren'Py..."
python tools/extract_to_po.py

echo ""
echo -e "${BLUE}Step 2/6:${NC} Opening Weblate for human review..."
echo "📊 Weblate URL: http://localhost:8080"
echo "   Username: admin"
echo "   Password: admin"
echo ""
open http://localhost:8080 2>/dev/null || echo "Please manually open: http://localhost:8080"

read -p "Press ENTER after completing your review in Weblate..."

echo ""
echo -e "${BLUE}Step 3/6:${NC} Instruction update (optional)"
read -p "Enter instruction (e.g., '敬語を控えめに') or press ENTER to skip: " instruction

if [[ -n "$instruction" ]]; then
    echo "$instruction" | python tools/auto_update.py
    echo -e "${GREEN}✓${NC} Instructions updated"
else
    echo "Skipping instruction update"
fi

echo ""
echo -e "${BLUE}Step 4/6:${NC} Running 4-agent ADK workflow..."
echo "(This may take several minutes depending on translation volume)"
python adk/adk_orchestrator.py

echo ""
echo -e "${BLUE}Step 5/6:${NC} Inserting translations back into Ren'Py..."
python tools/insert_from_po.py

echo ""
echo -e "${BLUE}Step 6/6:${NC} Launching Ren'Py preview..."
echo ""
echo -e "${GREEN}✓ Pipeline complete!${NC}"
echo ""
read -p "Launch Ren'Py now? (y/n): " launch

if [[ "$launch" == "y" || "$launch" == "Y" ]]; then
    if command -v renpy &> /dev/null; then
        renpy renpy/game
    else
        echo -e "${YELLOW}⚠️  Ren'Py command not found${NC}"
        echo "Please install Ren'Py or manually launch: renpy/game"
    fi
else
    echo "You can manually launch Ren'Py later with: renpy renpy/game"
fi

echo ""
echo "🎭 LALA pipeline finished successfully!"
