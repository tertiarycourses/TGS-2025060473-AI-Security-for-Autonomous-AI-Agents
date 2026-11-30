#!/usr/bin/env bash
# Single-command aligned build: labs + prompts page, deck, LP, LG; PDFs with page-numbered TOCs.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$HERE/../../../.." && pwd)"; CW="$REPO/courseware"; SOFFICE="${SOFFICE:-soffice -env:UserInstallation=file:///tmp/lo_tgs60473_build}"   # own LibreOffice profile: parallel sessions kill the shared one
NAME=$(cd "$HERE" && python3 -c "import course_data as C;print(C.DECK_NAME)"); LP=$(cd "$HERE" && python3 -c "import course_data as C;print(C.LP_NAME)"); LG=$(cd "$HERE" && python3 -c "import course_data as C;print(C.LG_NAME)")
# iCloud evicts assets ("dataless" files that Pillow cannot read, 30 Nov 2026): read them all once so they download first.
find "$REPO/courseware/assets" -type f -exec cat {} + >/dev/null
python3 "$HERE/build_labs.py"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1400,1000 --screenshot="$CW/assets/v5/prompts-page.png" "file://$REPO/prompts/index.html" >/dev/null 2>&1 || true
python3 "$HERE/build_slides.py"
cd "$CW"
# The deck PDF must exist before the LG is built: the LG embeds slide images rendered from it.
# Converting it last only worked while the previous version's PDF had the same file name.
$SOFFICE --headless --convert-to pdf "$NAME.pptx" >/dev/null 2>&1
[ -f "$NAME.pdf" ] || { echo "deck PDF missing: $NAME.pdf"; exit 1; }
python3 "$HERE/build_lesson_plan.py"; python3 "$HERE/build_learner_guide.py"
for f in "$LP" "$LG"; do $SOFFICE --headless --convert-to pdf "$f.docx" >/dev/null 2>&1; python3 "$HERE/inject_toc.py" "$f.docx" "$f.pdf" 2; $SOFFICE --headless --convert-to pdf "$f.docx" >/dev/null 2>&1; done
echo built; ls -la "$CW" | grep -F -e "$NAME" -e "Lesson Plan" -e "Learner Guide"
