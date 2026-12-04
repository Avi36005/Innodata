#!/bin/zsh
# 3 Dec: at 19:30 IST rebuild the report and the deck from whatever has finished by then (team lead submits at 20:00).
cd "${0:A:h}/.."
while [[ $(date +%H%M) -lt 1930 ]]; do sleep 60; done
echo "== $(date) report"; .venv/bin/ofactory report > evidence/report_final_3dec.log 2>&1; echo "report exit $?"
echo "== deck"; python3 submission/build_idea_pptx.py submission/deck_img
mkdir -p /private/tmp/claude-501/lo_profile/user/fonts && cp submission/fonts/*.ttf /private/tmp/claude-501/lo_profile/user/fonts/
cd submission && /Applications/LibreOffice.app/Contents/MacOS/soffice -env:UserInstallation=file:///private/tmp/claude-501/lo_profile --headless --convert-to pdf Kryptonite_Idea_Submission.pptx >/dev/null 2>&1
ls -la Kryptonite_Idea_Submission.pdf; python3 count_chars.py; echo "done $(date)"
