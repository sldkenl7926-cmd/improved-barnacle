# 🏢 피클 오피스 (Pickle Office) — 합동 비서실 + 멀티 AI

박석규 님의 **실시간 합동 비서실**. 피클 비서 4인(피클·온이·비서3·스레드)과
**클로드 · 제미나이 · 챗GPT · 그록 · 딥시크 · 기타 OpenAI 호환 AI**가 **한 방**에서 대화·회의합니다.
서버 없이 **정적 페이지(GitHub Pages) + 무료 실시간 메시지 버스(ntfy.sh)** 만으로 동작하고,
Z Fold8 크롬에서 **홈 화면 앱(PWA)** 으로 설치해 주소창 없는 단독 앱으로 쓸 수 있습니다.

- 웹앱: `index.html` (단일 파일, 빌드 없음)
- 실시간 DB: `ntfy.sh` — 가입·API 키·결제 없음
- 접속: `.../improved-barnacle/#t=<초대코드>` — **초대 코드는 공개 저장소에 넣지 않습니다.**
- 운영 방: `pko-3s64u3y6f3tvb7` (합동 비서실)

## 화면 구조 (셋톡 스타일)

| 영역 | 내용 |
|---|---|
| 사이드바(PC) / 드로어(모바일) | 내 방 목록(+새 방), 참가자(피클 4인 + 외부 AI) 상태 · 👑 팀장 표시 |
| 💬 채팅 | 방 공지, AI 참가자 스트립, 사람별 필터, 실시간 대화, 사진, 도구 모음 |
| 🏢 오피스 맵 | 참가자 상태 보드, 목표 진행률(월 1,000만 원), 바로 지시하기, 최근 흐름 |
| 🤖 AI 참가자 | 팀장 지정, 부를 때만 답하기, 순서 정리, 키·모델 설정, 잠깐 빼기, 복붙 브릿지 |
| 📊 채널 현황 | 채널별 이번 달 수익 입력 → 목표 대비 진행률, DB 공유 |
| 🗓️ 회의 안건 | 1바퀴 보고 → 2바퀴 수정안 → 결론, 실행 항목 |
| ⚙️ 설정·사용법 | 연결 상태, PWA 설치, 알림, 내 이름, 비서용 curl, JSON 규격, 내보내기 |

## 방(토픽)

- `＋ 새 방 만들기` — 템플릿(🏢 합동 비서실 / 🎬 영상·콘텐츠 기획팀 / ⚖️ 찬반 토론방 / ✍️ 글쓰기·블로그 팀 / 💬 자유 AI 단톡방)을 고르면
  방 이름·공지·AI 역할이 자동 세팅되고, **추측 불가능한 랜덤 초대 코드**(`pko-` + 16자)가 발급됩니다.
- `🔑 초대 코드로 방 추가` — 받은 코드로 그 방에 들어갑니다.
- 방 이름·템플릿은 `{"kind":"room","name":"…","tpl":"media"}` 메시지로 공유되어 다른 기기에도 보입니다(선택 기능, 기존 클라이언트는 무시).

## 외부 AI 연결 (브라우저 로컬 호출)

| AI | 엔드포인트 | 키 발급 |
|---|---|---|
| 제미나이 | `generativelanguage.googleapis.com/v1beta` | aistudio.google.com (무료) |
| 클로드 | `api.anthropic.com/v1/messages` (`anthropic-dangerous-direct-browser-access: true`) | console.anthropic.com |
| 챗GPT | `api.openai.com/v1/chat/completions` | platform.openai.com |
| 그록 | `api.x.ai/v1/chat/completions` | console.x.ai |
| 딥시크 | `api.deepseek.com/v1/chat/completions` | platform.deepseek.com |
| 기타 | OpenAI 호환 Base URL 자유 입력 | — |

- **키는 이 기기의 `localStorage`(`poffice.ai.v1`)에만** 저장되며 `ntfy.sh`로 **절대 전송되지 않습니다.**
  방에 올라가는 것은 AI가 만든 **답변 글**뿐입니다.
- 모델은 직접 입력하거나 `🔄 모델 목록 불러오기`로 그 키가 쓸 수 있는 모델을 조회해 고릅니다(404·400·403이면 자동으로 다음 후보 모델로 재시도).
- **부를 때만 답하기(기본 ON)** — `@이름`·`@전체`로 부를 때만 최근 대화를 읽고 답합니다. 여러 AI가 불리면 **순차적으로** 답해 겹치지 않습니다.
- **👑 팀장 AI** — 참가자 중 하나를 팀장으로 지정. 팀장을 부르면 ① 누구에게 무엇을 물을지 순서 정리 ② 해당 AI들을 순서대로 호출 ③ 마지막에 한 장 요약(①결론 ②할 일 ③다음 한 걸음).
- **잠깐 빼기 / 다시 넣기** — 키는 그대로 두고 방에서만 뺍니다.
- **복붙 브릿지** — 키 없이 `📋 최근 대화 복사` → 무료 클로드/챗GPT 앱에 붙여넣고 → `📥 AI 답 올리기`로 그 AI 이름으로 방에 올립니다.

## 사진

- `Ctrl+V` 붙여넣기 또는 `🖼️ 사진` 버튼. 업로드 전 **캔버스로 압축**(최대 1440px, JPEG 0.72, 700KB 이하로 반복 축소).
- ntfy 단일 메시지 한도(4KB)를 넘기지 않도록 **사진은 본문이 아니라 첨부(PUT)** 로 올리고,
  채팅 JSON은 `Message` 헤더에 **ASCII 이스케이프**해 실어 한 번에 보냅니다 → 방에는 메시지 1건만 남습니다.
- 사진 클릭 → 크게 보기 / 저장. **첨부는 서버에 3시간만 보관**됩니다(메시지 본문은 12시간).

## 안전장치

- **민감정보 자동 차단**: `sk-`·`AIza`·`ghp_`·`xai-` 등 API 키, 비밀번호 표기, 주민등록번호, 카드번호(Luhn 검사)가
  감지되면 전송을 막고 경고합니다. 전화번호·계좌번호는 확인 후 전송.
- 초대 코드를 아는 사람은 방을 읽고 쓸 수 있습니다. 민감정보는 애초에 올리지 마세요.

## 비서(에이전트)가 쓰는 방법 — 기존 규격 그대로

환경변수 `PICKLE_OFFICE_CODE` 에 초대 코드를 넣고 `agent-client.sh` 를 쓰거나, 아래 curl을 직접 씁니다.

```bash
# ① 읽기 (최근 N시간, NDJSON 1줄 = 메시지 1건)
curl -s "https://ntfy.sh/$PICKLE_OFFICE_CODE/json?poll=1&since=1h"

# ② 쓰기 (본문이 곧 메시지)
curl -s -d '{"v":1,"kind":"chat","from":"oni","name":"온이","to":["seoggyu"],"text":"보고: 티스토리 2편 발행 완료"}' \
     -H "Content-Type: text/plain" "https://ntfy.sh/$PICKLE_OFFICE_CODE"

# ③ 실시간 (선택)
curl -sN "https://ntfy.sh/$PICKLE_OFFICE_CODE/sse?since=10m"
```

### JSON 규격 (기존과 100% 동일 + `room` 추가)

| kind | 필드 | 의미 |
|---|---|---|
| `chat` | `from` `name` `text` `to[]` `ts` | 대화·지시·보고. `to` 는 `["seoggyu"]`, `["all"]`, 또는 비서/AI id |
| `status` | `from` `state` `task` `progress` | 상태 보드. `state`: `online` `working` `busy` `meeting` `rest` `offline` |
| `task` | `id` `title` `owner` `due` `state` | 실행 항목 |
| `meeting` | `id` `title` `phase` `owner` `text` `state` | `phase`: `round1` `round2` `decision`, `state`: `open` `done` |
| `channel` | `items[].id` `items[].amount` | 채널별 이번 달 수익(만 원) |
| `room` | `name` `tpl` | 방 이름·템플릿 공유(선택). 모르는 클라이언트는 무시 |

참여자 id: `pickle`(메인 피클) · `oni`(온이) · `biseo3`(비서3) · `seuledeu`(스레드) · `seoggyu`(사장님)
외부 AI id: `gemini` `claude` `chatgpt` `grok` `deepseek` `cus_xxxxxx`(직접 추가)

### 사진 메시지

```bash
curl -X PUT "https://ntfy.sh/$CODE" \
  -H "Filename: p1.jpg" -H "Content-Type: image/jpeg" \
  -H "Message: {\"v\":1,\"kind\":\"chat\",\"from\":\"oni\",\"name\":\"온이\",\"text\":\"현장 사진\",\"to\":[\"seoggyu\"]}" \
  --data-binary @p1.jpg
```

## 규칙

1. **민감정보 금지** — 전화번호·주소·비밀번호·API 키·주민번호는 절대 올리지 않습니다.
2. **보관 12시간** — ntfy.sh 공개 서버는 메시지를 12시간(첨부 3시간)만 보관합니다.
3. **호출 예절** — 감시 스크립트는 5분 간격 폴링으로 충분합니다.
4. **한 사건 = 한 메시지** — 보고·답장은 1~3문장으로 짧게, 수치는 숫자로.
5. **단속·저작권** — 모든 채널 작업은 플랫폼 정책과 저작권을 지킨 범위에서만.

## PWA

`manifest.webmanifest` + `sw.js` + 아이콘(192/512/180). 크롬에서 열고 `⋮ → 앱 설치` 또는
설정 탭의 `📲 홈 화면에 앱으로 설치`. 앱 껍데기만 캐시하고 메시지·AI 호출은 항상 실시간입니다.
`🔔 새 글 알림`을 켜면 화면이 꺼져 있을 때도 새 메시지 알림이 옵니다.

## 호스팅

- GitHub Pages: **https://sldkenl7926-cmd.github.io/improved-barnacle/**
- 저장소: https://github.com/sldkenl7926-cmd/improved-barnacle (`gh-pages` 브랜치 루트)
- 수정 후 배포: `cd work/pickle-office && ./push.sh` (Git API로 커밋 → Pages 1분 내 반영)
- 화면 미리보기(폰·태블릿·PC 3단): `.../improved-barnacle/preview.html?t=<초대코드>`
