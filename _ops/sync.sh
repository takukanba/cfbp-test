#!/bin/bash
# 作業場所の最新ファイルを _ops に写して GitHub に保存する（作業のたびに実行）
set -e
R=/home/claude/cfbp-test; O=$R/_ops
cd $R && git pull -q
cp /home/claude/staging/*.html /home/claude/staging/*.py $O/staging/ 2>/dev/null || true
for n in /home/claude/igpost/no*; do b=$(basename $n); mkdir -p $O/igpost/$b; cp $n/[1-6].jpg $n/caption.txt $O/igpost/$b/ 2>/dev/null || true; done
cp /home/claude/igpost/stage.sh $O/igpost/; cp /home/claude/igrender/render.py $O/igrender/
cp /home/claude/canvas3/project/*.dc.html /home/claude/canvas3/project/canvas.json $O/canvas/
git add _ops; if ! git diff --cached --quiet; then git commit -qm "仕組みのファイルを保存" && git -c push.negotiate=true push -q; fi
echo synced
