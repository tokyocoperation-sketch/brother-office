#!/usr/bin/env bash
# 브라더부동산 AI 오피스 — GitHub Pages 배포 스크립트
# 사용법: bash deploy.sh
# 전제: gh가 tokyocoperation-sketch 계정으로 로그인되어 있고, 저장소 생성 + Pages 권한이 있어야 한다.
set -euo pipefail

OWNER="tokyocoperation-sketch"
REPO="brother-office"
DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$DIR"

echo "== 1) 저장소 확인/생성 =="
if gh repo view "$OWNER/$REPO" >/dev/null 2>&1; then
  echo "이미 있음: $OWNER/$REPO"
else
  if ! gh repo create "$REPO" --public --source=. --remote=origin --push \
       --description "브라더부동산 AI 오피스 — 2거점 × 8채널 × 4비서 관제판 (비식별)"; then
    echo
    echo "!! 저장소 생성 권한이 없습니다 (Resource not accessible by integration)."
    echo "   → github.com/apps/pickle/installations/new 에서 Pickle GitHub 앱에 저장소 생성 권한을 주거나,"
    echo "   → github.com/new 에서 '$REPO'(Public, README 없이)를 만든 뒤 다시 실행하세요."
    exit 1
  fi
fi

echo "== 2) 푸시 =="
git branch -M main
git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/$OWNER/$REPO.git"
git push -u origin main

echo "== 3) GitHub Pages 활성화 (main / root) =="
gh api -X POST "repos/$OWNER/$REPO/pages" \
  -f "source[branch]=main" -f "source[path]=/" 2>/dev/null \
  || gh api -X PUT "repos/$OWNER/$REPO/pages" \
     -f "source[branch]=main" -f "source[path]=/" 2>/dev/null \
  || echo "Pages API 권한 없음 — 저장소 Settings > Pages 에서 Source: Deploy from a branch / main / (root) 로 직접 켜야 합니다."

echo "== 4) 빌드 대기 =="
URL="https://$OWNER.github.io/$REPO/"
for i in $(seq 1 20); do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$URL" || true)
  echo "  시도 $i: HTTP $code"
  [ "$code" = "200" ] && break
  sleep 15
done

echo
echo "배포 URL: $URL"
echo "저장소: https://github.com/$OWNER/$REPO"
