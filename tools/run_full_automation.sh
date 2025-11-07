#!/bin/bash
# LALA Full Automation Script
# Runs all automated tasks: screenshots, testing, report generation

set -e  # Exit on error

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

echo "========================================"
echo "🚀 LALA Full Automation"
echo "========================================"
echo ""

# Change to project root
cd "$PROJECT_ROOT"

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Step 1: Weblate Screenshots
echo ""
echo "========================================"
echo "📷 Step 1: Capturing Weblate Screenshots"
echo "========================================"
echo ""
python tools/screenshot_weblate.py
SCREENSHOT_STATUS=$?

# Step 2: Instruction Update Testing
echo ""
echo "========================================"
echo "🧪 Step 2: Testing Instruction Updates"
echo "========================================"
echo ""
python tools/test_instruction_update.py
TEST_STATUS=$?

# Step 3: Generate Summary Report
echo ""
echo "========================================"
echo "📊 Step 3: Generating Summary Report"
echo "========================================"
echo ""

REPORT_FILE="docs/automation_report_$(date +%Y%m%d_%H%M%S).md"

cat > "$REPORT_FILE" <<EOF
# LALA Automation Report

**Generated**: $(date '+%Y-%m-%d %H:%M:%S')

---

## 1. Weblate Screenshot Capture

EOF

if [ $SCREENSHOT_STATUS -eq 0 ]; then
    cat >> "$REPORT_FILE" <<EOF
**Status**: ✅ SUCCESS

Screenshots captured and saved to \`docs/demo/screenshots/\`:
EOF

    # List screenshot files
    if [ -d "docs/demo/screenshots" ]; then
        for file in docs/demo/screenshots/*.png; do
            if [ -f "$file" ]; then
                echo "- \`$(basename "$file")\`" >> "$REPORT_FILE"
            fi
        done
    fi
else
    cat >> "$REPORT_FILE" <<EOF
**Status**: ❌ FAILED

Please check Weblate is running: \`docker-compose up -d\`
EOF
fi

cat >> "$REPORT_FILE" <<EOF

---

## 2. Instruction Update Testing

EOF

if [ $TEST_STATUS -eq 0 ]; then
    cat >> "$REPORT_FILE" <<EOF
**Status**: ✅ ALL TESTS PASSED

See detailed results in \`docs/test_report.json\`
EOF
else
    cat >> "$REPORT_FILE" <<EOF
**Status**: ⚠️ SOME TESTS FAILED

See detailed results in \`docs/test_report.json\`
EOF
fi

# Extract test stats if report exists
if [ -f "docs/test_report.json" ]; then
    cat >> "$REPORT_FILE" <<EOF

### Test Statistics

EOF

    TOTAL=$(grep -o '"total": [0-9]*' docs/test_report.json | grep -o '[0-9]*')
    PASSED=$(grep -o '"passed": [0-9]*' docs/test_report.json | grep -o '[0-9]*')
    FAILED=$(grep -o '"failed": [0-9]*' docs/test_report.json | grep -o '[0-9]*')

    cat >> "$REPORT_FILE" <<EOF
- **Total Tests**: $TOTAL
- **Passed**: $PASSED
- **Failed**: $FAILED
EOF
fi

cat >> "$REPORT_FILE" <<EOF

---

## 3. Next Steps

### Manual Tasks Remaining

1. **Ren'Py Screenshots** (Manual - see \`docs/RENPY_SCREENSHOT_CHECKLIST.md\`)
   - Launch Ren'Py: \`renpy renpy/game\`
   - Capture title screen (English/Japanese)
   - Capture dialogue scenes
   - Capture menu selections

2. **Demo Video Recording** (Optional)
   - Use QuickTime Player: File → New Screen Recording
   - Record full playthrough (5 minutes)
   - Save to \`docs/demo/videos/\`

3. **Paper Review & Submission**
   - Review draft papers in \`docs/paper/\`
   - Add screenshots/figures
   - Proofread and finalize
   - Submit to target conference/journal

### Documentation Files Generated

- Japanese Paper: \`docs/paper/2025-11-06_lala_paper_jp.md\`
- English Paper: \`docs/paper/2025-11-06_lala_paper_en.md\`
- Ren'Py Guide: \`docs/RENPY_PREVIEW_GUIDE.md\`
- Screenshot Checklist: \`docs/RENPY_SCREENSHOT_CHECKLIST.md\`

---

**Automation Complete** ✅
EOF

echo ""
echo "✅ Automation complete!"
echo ""
echo "📄 Summary report saved: $REPORT_FILE"
echo ""

# Display report
cat "$REPORT_FILE"

# Exit with combined status
if [ $SCREENSHOT_STATUS -eq 0 ] && [ $TEST_STATUS -eq 0 ]; then
    echo ""
    echo "🎉 All automated tasks completed successfully!"
    exit 0
else
    echo ""
    echo "⚠️ Some tasks encountered issues. Please review the report."
    exit 1
fi
