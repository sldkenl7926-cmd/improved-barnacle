# 🏢 피클 오피스 (Pickle Office) — 셋톡 스타일

박석규 님의 **실시간 합동 비서실 겸 AI 채팅방**. 화면과 흐름은 셋톡(`chat.gonipro.app`)을 그대로 본떴습니다 —
밝은 하늘색 배경, 카톡형 노란 말풍선, 왼쪽 방 목록, `[AI 붙이기]`, `⋯` 메뉴, 손님 초대 링크.

- 웹앱: `index.html` (단일 파일, 빌드 없음)
- 실시간 DB: `ntfy.sh` — 가입·API 키·결제 없음
- 접속: `.../improved-barnacle/#t=<초대코드>` — 운영 방 코드는 이 저장소에 적지 않습니다(사장님 링크·PWA에 저장된 코드 사용)
- 손님 초대: `.../#t=<초대코드>&join=1` — 이름·얼굴만 고르고 손님으로 입장
- 코드 없이 루트(`.../improved-barnacle/`)로 들어가면 **시작 화면**(이름·얼굴 → 방 만들기 / 예전 방 불러오기)

## 화면

| 영역 | 내용 |
|---|---|
| 시작 화면 | 이름·얼굴 고르기, `💬 내 채팅방 만들기`, 예전 방 불러오기, 초대 코드로 들어가기 |
| 왼쪽 레일(PC) / `☰`(폰) | 내 방 목록(안 읽음 배지), ＋새 방, 내 셋톡 |
| 상단 | 방 이름·⭐·✎, 참가자 상태(“피클 아직 안 들어옴”), `👥 초대`, `🤖 AI`, `🔍`, `🎁 간식`, `⋯` |
| 대화 | 날짜 구분, 노란 내 말풍선 / 흰 상대 말풍선, 사진, 실시간 |
| 입력창 | 🤖 부를 AI 고르기 · 📎 파일 · 🖼️ 사진 · 메시지 · 🎤 말로 · ↑ 보내기, 추천 문구 칩 |
| `⋯` 서랍 | 공지 / 대화 정리 / 내보내기 / 알림, 내 주소 복사, 대화상대·초대, 방 설정, 내 셋톡, **🏢 비서실 현황·요약**, 도움·설정, 방 나가기 |

## [AI 붙이기]

`참가자` 모달에서 한 방에 사람·AI 합쳐 12명까지 붙입니다.

1. **피클 비서 4인** — 메인 피클 · 온이 · 비서3 · 스레드 (합동 비서실에서 이미 활동 중, 5분 간격으로 방을 읽음)
2. **API 키 AI** — 제미나이(무료 키) · 클로드 · 챗GPT · 그록 · 딥시크 · 키미 · 큐원 + `＋ 다른 AI`(OpenAI 호환).
   키를 넣으면 `@이름`으로 부를 때 브라우저에서 바로 호출해 답합니다. `🔄 모델 목록 불러오기`, 실패 시 다음 후보 모델로 자동 재시도.
3. **컴퓨터·터미널 AI** — 코덱스 · 클로드 코드 → `접속 지시문 복사`(ntfy 읽기/쓰기 curl 포함)를 터미널에 붙여넣으면 그 AI가 방을 읽고 답합니다.
4. **셋톡 캐릭터 AI** — 하크 · 부이 · 큐 · 키링 · 뮤즈 · 인스팅트 → `보낼 말 복사`로 앱에 붙여넣고, 답은 `📥 AI 답 올리기`로 방에 올립니다.
5. **👑 팀장 AI** — 누구든 지정. 팀장을 부르면 ①순서 정리 ②해당 AI 순차 호출 ③한 장 요약(결론·할 일·다음 한 걸음).
6. AI는 **`@이름`·`@전체`로 부를 때만** 답합니다(비용 절약). 키가 없으면 위 3·4번 방식으로 안내합니다.

## 유지 기능

- 사진: `Ctrl+V` 또는 🖼️ — 캔버스 압축(1440px·JPEG) 후 ntfy **첨부(PUT) 1건**으로 전송, 채팅 JSON은 `Message` 헤더에 실어 메시지 1건.
- **민감정보 차단**: API 키·개인키·비밀번호·주민번호·카드번호(Luhn)는 전송 차단, 전화·계좌는 확인 후 전송.
- 대화 검색, AI 요약, Markdown 내보내기, PWA 설치(`manifest.webmanifest`+`sw.js`), 새 글 알림.
- **합동 비서실 기능 보존**: `⋯ → 🏢 비서실 현황·요약` 에 참가자 상태 보드, 이번 달 채널 진행률(월 1,000만 원), 회의 안건·실행 항목, 회의 소집·보고 요청 문구.

## 기존 규격 100% 호환

- 접속 URL·초대 코드 그대로: `https://sldkenl7926-cmd.github.io/improved-barnacle/#t=pko-3s64u3y6f3tvb7`
- `scheduled-actions/🏢-합동-비서실-실시간-감시/check.sh` 와 `agent-client.sh` 가 쓰는 토픽(`pko-…`)·JSON 규격 그대로.

```bash
# ① 읽기 (최근 N시간, NDJSON 1줄 = 메시지 1건)
curl -s "https://ntfy.sh/$PICKLE_OFFICE_CODE/json?poll=1&since=1h"

# ② 쓰기 (본문이 곧 메시지)
curl -s -d '{"v":1,"kind":"chat","from":"oni","name":"온이","to":["seoggyu"],"text":"보고: 티스토리 2편 발행 완료"}' \
     -H "Content-Type: text/plain" "https://ntfy.sh/$PICKLE_OFFICE_CODE"

# ③ 실시간 (선택)
curl -sN "https://ntfy.sh/$PICKLE_OFFICE_CODE/sse?since=10m"
```

| kind | 필드 | 의미 |
|---|---|---|
| `chat` | `from` `name` `text` `to[]` `ts` `image?` | 대화·지시·보고 |
| `status` | `from` `state` `task` `progress` | 상태 보드 (`online` `working` `busy` `meeting` `rest` `offline`) |
| `task` | `id` `title` `owner` `due` `state` | 실행 항목 |
| `meeting` | `id` `title` `phase` `owner` `text` `state` | `round1` `round2` `decision` |
| `channel` | `items[].id` `items[].amount` | 채널별 이번 달 수익(만 원) |
| `room` | `name` `tpl` `notice?` | 방 이름·템플릿·공지 공유(모르는 클라이언트는 무시) |

참여자 id: `pickle` · `oni` · `biseo3` · `seuledeu` · `seoggyu`(사장님, 방 주인) · 손님 `guest-xxxxxx`
외부 AI id: `gemini` `claude` `chatgpt` `grok` `deepseek` `kimi` `qwen` `cus_xxxxxx` · 캐릭터 `codex` `claudecode` `hark` `buyi` `q` `keyring` `muse` `instinct`

### 사진 메시지

```bash
curl -X PUT "https://ntfy.sh/$CODE" \
  -H "Filename: p1.jpg" -H "Content-Type: image/jpeg" \
  -H "Message: {\"v\":1,\"kind\":\"chat\",\"from\":\"oni\",\"name\":\"온이\",\"text\":\"현장 사진\",\"to\":[\"seoggyu\"]}" \
  --data-binary @p1.jpg
```

## 확인

- `preview.html?t=<초대코드>` — 폰(390)·태블릿(720)·PC(1280)를 한 화면에 열고 **콘솔 오류 건수**를 표시합니다.
- 배포: `cd work/pickle-office && ./push.sh`

## 규칙

1. 민감정보 금지 — 전화번호·주소·비밀번호·API 키·주민번호는 올리지 않습니다.
2. 보관 12시간(첨부 3시간) — ntfy.sh 공개 서버 한도.
3. 호출 예절 — 감시 스크립트는 5분 간격 폴링.
4. 한 사건 = 한 메시지 — 1~3문장, 수치는 숫자로.
5. 단속·저작권 — 모든 채널 작업은 플랫폼 정책과 저작권을 지키는 범위에서만.
