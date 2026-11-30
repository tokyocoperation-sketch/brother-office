# 브라더부동산 AI 오피스

브라더부동산(전주 상업용 부동산 중개) 4비서 운영 관제판입니다.
`BROTHER OS v1.0` — 2거점 × 8채널 × 4비서 × 캘린더 8개 + 태스크 2리스트 기준.

- 배포: https://tokyocoperation-sketch.github.io/brother-office/ *(GitHub Pages · main / root, 2026-12-01 배포)*
- 폰 홈화면에 추가하면 앱처럼 열립니다(iOS Safari 공유 → 홈 화면에 추가 / Android Chrome → 앱 설치).
- **배포 전에도 쓸 수 있는 단일 파일**: `downloads/brother-ai-office.html` (이미지·데이터 인라인, 파일로 바로 열림).

## 구조

| 파일 | 역할 |
|---|---|
| `index.html` | 화면 전체(HTML·CSS·JS 단일 파일). `office-data.json`이 있으면 자동으로 다시 읽습니다. |
| `office-data.json` | **데이터만 따로.** 비서가 이 파일만 갱신하면 화면이 따라옵니다. |
| `assets/office-map.jpg` | 아이소메트릭 오피스 도면 |
| `manifest.webmanifest` | 홈화면 추가용 설정 |

## 갱신 방법

`office-data.json`의 아래 값만 고치면 됩니다.

- `meta.generated_at` / `meta.generated_label` — 기준 시각(바뀌면 화면이 자동 새로고침)
- `signal.schedules_today`, `signal.tasks_active`, `signal.due_today`, `signal.approvals_pending`
- `buckets[].count` — 말머리별 활성 건수
- `today[]` — 오늘 일정(비식별 제목)
- `agents[].tasks` / `agents[].due_today` / `agents[].today[]` — 부스별 현황

## 절대 규칙 (비식별)

이 저장소는 공개입니다. **실명·전화번호·주민번호·계좌번호·상세 번지·계약서 원본·대외비 조건을 넣지 않습니다.**
매물번호·카테고리·동네명(객사, 서신동, 신시가지 등)·단계·건수만 표시합니다.

## 빌드

```bash
python3 build.py   # index.template.html + office-data.json -> index.html, downloads/brother-ai-office.html
```

`office-data.json`만 직접 고치는 경우에는 빌드 없이 커밋해도 됩니다(화면이 JSON을 읽습니다).

## 배포

```bash
bash deploy.sh     # 저장소 확인·push·Pages 활성화·200 확인
```

현재 Pages 설정: **Deploy from a branch · main · / (root)**. `.nojekyll` 포함이라 Jekyll 처리를 거치지 않습니다.

Pickle GitHub 연결에는 저장소 생성·Pages 권한이 없어서, 최초 저장소 생성과 Pages 토글은 GitHub 웹에서 했습니다(2026-12-01 01:25). 이후 데이터 갱신·코드 수정은 `git push`만 하면 됩니다.
