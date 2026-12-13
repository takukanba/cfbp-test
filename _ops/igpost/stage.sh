#!/bin/bash
# 使い方: stage.sh N  → 画像をHPリポジトリの ig/noN/ に置いて公開し、投稿用URLを表示する
set -e
N=$1; R=/home/claude/cfbp-test
cd $R && git pull -q
mkdir -p ig/no$N && cp /home/claude/igpost/no$N/[1-6].jpg ig/no$N/
git add ig/no$N; if ! git diff --cached --quiet; then git commit -qm "Instagram用画像 No.$N" && git -c push.negotiate=true push -q; fi
for i in 1 2 3 4 5 6; do echo "https://takukanba.com/ig/no$N/$i.jpg"; done
