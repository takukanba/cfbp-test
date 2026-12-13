#!/bin/bash
# 作業場所が消えたときに、研究ノートとInstagramの仕組みを元に戻す
# 使い方: bash /home/claude/cfbp-test/_ops/restore.sh
set -e
O=/home/claude/cfbp-test/_ops
mkdir -p /home/claude/staging /home/claude/igpost /home/claude/igrender/out /home/claude/canvas3/project
cp -n $O/staging/* /home/claude/staging/
cp -rn $O/igpost/* /home/claude/igpost/
cp -n $O/igrender/render.py /home/claude/igrender/
cp -n $O/canvas/* /home/claude/canvas3/project/
cp -n $O/assets/icon_book_tight.jpg /home/claude/
chmod +x /home/claude/igpost/stage.sh
echo "restored"
