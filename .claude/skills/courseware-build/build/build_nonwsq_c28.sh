#!/usr/bin/env bash
# Build the non-WSQ twin C28 "Security and Governance for AI Agents" from this single source into the C28 repo.
# Same generators as the WSQ course (NONWSQ=1): labs + prompts page, simulator, deck, LP, LG, PDFs.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; WSQ_REPO="$(cd "$HERE/../../../.." && pwd)"; SOFFICE="${SOFFICE:-soffice -env:UserInstallation=file:///tmp/lo_c28_build}"   # own profile: a peer build that kills the shared LibreOffice profile left the deck PDF missing (30 Nov 2026)
export NONWSQ=1 COURSE_REPO="${COURSE_REPO:-$HOME/Documents/Supporting Document/Tertiary Infotech/Tertiary Non-WSQ Projects/C28-AI-Agent-Security}"
CW="$COURSE_REPO/courseware"; mkdir -p "$CW"
NAME=$(cd "$HERE" && python3 -c "import course_data as C;print(C.DECK_NAME)"); LP=$(cd "$HERE" && python3 -c "import course_data as C;print(C.LP_NAME)"); LG=$(cd "$HERE" && python3 -c "import course_data as C;print(C.LG_NAME)")
# iCloud evicts assets ("dataless" files that Pillow cannot read, 30 Nov 2026): read them all once so they download first.
find "$WSQ_REPO/courseware/assets" -type f -exec cat {} + >/dev/null
python3 "$HERE/build_labs.py"

# Simulator: the WSQ page with the course identity swapped and no assessment wording.
mkdir -p "$COURSE_REPO/simulator"
python3 - "$WSQ_REPO/simulator/index.html" "$COURSE_REPO/simulator/index.html" <<'PY'
import re, sys
s = open(sys.argv[1], encoding="utf-8").read()
for a, b in [("WSQ course TGS-2025060473 AI Security for Autonomous AI Agents", "course C28 Security and Governance for AI Agents"),
             ("TGS-2025060473 · AI Security for Autonomous AI Agents", "C28 · Security and Governance for AI Agents"),
             ("TGS-2025060473 AI Security for Autonomous AI Agents", "C28 Security and Governance for AI Agents"),
             ("· TGS-2025060473</title>", "· C28</title>"),
             ("Screenshot it for Case Study Task 3.", "Screenshot it for your lab record."),
             ("AI Agent Security Simulator", "Security and Governance Simulator")]:
    s = s.replace(a, b)
left = re.findall(r".{0,40}(?:TGS-\d|WSQ|SkillsFuture|Case Study (?:Task|Q)\d|[Aa]ssessment).{0,40}", s)
if left: sys.exit("simulator still holds WSQ/assessment wording:\n" + "\n".join(left))
open(sys.argv[2], "w", encoding="utf-8").write(s); print("built simulator/index.html")
PY

# The deck shows the C28 prompts page: re-shoot it from the page just built.
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1400,1000 --screenshot="$WSQ_REPO/courseware/assets/v5/prompts-page-c28.png" "file://$COURSE_REPO/prompts/index.html" >/dev/null 2>&1 || true
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1400,1000 --screenshot="$WSQ_REPO/courseware/assets/v6/sim-home-c28.png" "file://$COURSE_REPO/simulator/index.html" >/dev/null 2>&1 || true
python3 "$HERE/build_slides.py"
cd "$CW"
# Blur WSQ-only words inside screenshots (Topic 1 slides copied from a WSQ deck show a TGS code, SSG, E-Attendance).
REDACT="$HOME/.claude/skills/non-wsq-courseware-build/scripts/redact_media.py"
python3 "$REDACT" "$NAME.pptx"
$SOFFICE --headless --convert-to pdf "$NAME.pptx" >/dev/null 2>&1
[ -f "$NAME.pdf" ] || { echo "deck PDF missing: $NAME.pdf"; exit 1; }
python3 "$HERE/build_lesson_plan.py"; python3 "$HERE/build_learner_guide.py"
python3 "$REDACT" "$LP.docx" "$LG.docx"
for f in "$LP" "$LG"; do $SOFFICE --headless --convert-to pdf "$f.docx" >/dev/null 2>&1; python3 "$HERE/inject_toc.py" "$f.docx" "$f.pdf" 2; $SOFFICE --headless --convert-to pdf "$f.docx" >/dev/null 2>&1; done
echo built; ls -la "$CW" | grep -F -e "$NAME" -e "LP-" -e "LG-"
