#!/bin/zsh
# 3 Dec: at 00:00 IST on 4 Dec (team lead: build at 12 am) rebuild the report and the deck from whatever has finished by then. 
cd "${0:A:h}/.."
target=$(date -j -f "%Y-%m-%d %H:%M:%S" "2026-12-04 00:00:00" +%s)
while [[ $(date +%s) -lt $target ]]; do sleep 60; done
echo "== $(date) report"; .venv/bin/ofactory report > evidence/report_final_3dec_late.log 2>&1; echo "report exit $?"
echo "== deck"; python3 submission/build_idea_pptx.py submission/deck_img
mkdir -p /private/tmp/claude-501/lo_profile/user/fonts && cp submission/fonts/*.ttf /private/tmp/claude-501/lo_profile/user/fonts/
cd submission && /Applications/LibreOffice.app/Contents/MacOS/soffice -env:UserInstallation=file:///private/tmp/claude-501/lo_profile --headless --convert-to pdf Kryptonite_Idea_Submission.pptx >/dev/null 2>&1
ls -la Kryptonite_Idea_Submission.pdf; python3 count_chars.py; echo "done $(date)"
