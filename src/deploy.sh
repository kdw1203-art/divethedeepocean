#!/bin/sh
# 빌드하고 커밋·푸시합니다 (Vercel이 main 브랜치를 바로 배포). 사용: sh src/deploy.sh "커밋 메시지"
set -e
cd "$(dirname "$0")/.."
git pull --ff-only
python3 src/build.py
git add -A
git commit -q -m "${1:-사이트 갱신}"
git push -q origin HEAD
git log --oneline -1
