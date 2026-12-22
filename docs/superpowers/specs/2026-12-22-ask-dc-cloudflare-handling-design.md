`ask-dc` 스킬 사용자(디시인사이드 여론 조사 요청자)를 위해, Cloudflare 차단 시 `NOT_FOUND` 오진과 병렬 요청 남발을 없애고 차단 상황에서도 예측 가능하게 대응하도록 수집기(`http.js`, `dc.mjs`)와 스킬 문서(`SKILL.md`)를 개선합니다.

## 요청 이해 내용
| # | 요청하신 내용 | 바뀔 결과 |
|---|---|---|
| 1 | "이와같은 문제가 발생하지 않도록 스킬을 수정해줘." | `dc.mjs read`가 Cloudflare 403 차단을 "삭제된 글(`NOT_FOUND`)"로 오진하지 않고 `BLOCKED`로 정확히 보고하며, 여러 글을 한꺼번에 병렬 요청해 차단을 유발하는 동작을 막고, 차단 발생 시 정해진 폴백 절차로 깔끔하게 결과를 안내합니다. **[confirmed]** |

## 말씀하지 않으셔서 제가 정한 사항   (❓ 답변 필요)
| # | 상황 | 제가 선택한 방향 | 다른 선택지 |
|---|---|---|---|
| 2 ❓ | `list`는 성공했지만 `read`가 Cloudflare 봇 검증으로 차단되었을 때 | 자동 우회 없이 즉시 본문 수집을 중단하고, 이미 수집한 목록(제목·추천/댓글 수·원문 링크) 기반의 `[부분 수집 보고서]` 포맷으로 출력 **[confirmed]** | 연결된 로컬 Chrome(`opencli` UI 모드)으로 전환해 사용자가 Chrome 창에서 직접 검증을 통과한 뒤 본문·댓글 수집 / 목록 요약 없이 차단 안내만 출력하고 종료 |
| 3 ❓ | 에이전트가 핵심 게시글 3~5개를 읽을 때 | `dc.mjs read`가 여러 URL을 한 번에 받아 단일 프로세스에서 순차 실행(요청 간격 1000ms)하고, 첫 `BLOCKED` 발생 시 남은 URL을 즉시 중단하며 `SKILL.md`에 병렬 호출 금지 명시 **[confirmed]** | `dc.mjs`는 1개 URL 인터페이스를 유지하고 `SKILL.md`에만 순차 실행·즉시 중단 지침 추가 / 요청 간격을 2~3초로 더 보수적으로 설정 |
| 4 | `readPost`가 HTTP 403·429·5xx 또는 Cloudflare 챌린지 HTML을 받았을 때 | `NOT_FOUND`(종료 코드 4) 대신 `BLOCKED`(종료 코드 5)와 구체적 원인(`Cloudflare anti-bot challenge (HTTP 403)` 등)을 반환하고, `NOT_FOUND`는 실제 404 또는 200 삭제 안내 페이지에만 사용 **[confirmed by default]** | HTTP 403만 `BLOCKED`로 분리하고 200 응답 본문의 챌린지 문자열 검사는 생략 |
| 5 | `SKILL.md`에서 `BLOCKED`(종료 코드 5) 에러를 만났을 때의 절차 | 기존 "잠시 후 1회 재시도, 계속되면 해당 글 제외" 규칙을 없애고, Cloudflare 차단 시 재시도·우회 시도 없이 즉시 중단하도록 변경 **[confirmed by default]** | 일시적 차단으로 보고 1회 재시도 유지 |
| 6 | `adapter/http.js`가 디시인사이드에 HTTPS GET 요청을 보낼 때 | `User-Agent` 외에 표준 브라우저 헤더(`Accept`, `Accept-Language: ko-KR,ko;q=0.9`, 목록 기준 `Referer`)를 기본 포함 **[confirmed by default]** | 현재처럼 `User-Agent`만 전송 |

> **#2 참고**: Chrome UI 폴백을 선택하면 사용자가 열린 Chrome 창에서 직접 검증을 통과해 본문·댓글까지 수집할 수 있지만, Chrome 실행·OpenCLI 연결이 필요해져 "브라우저 불필요" 전제(`SKILL.md:27`)가 예외적으로 깨집니다.

**기존 규칙 준수:**
- 차단이나 검색 결과 부재 시 외부 검색·타 커뮤니티로 우회하지 않음 (`ask-dc/SKILL.md:17`, `ask-dc/SKILL.md:120`)
- `listGallery`의 상태 코드 분기(404 → `NOT_FOUND`, 기타 비-200 → `BLOCKED`)와 `readPost` 동작을 일치시킴 (`ask-dc/adapter/http.js:378-379`)
- `dc.mjs` 종료 코드 체계(`NOT_FOUND=4`, `BLOCKED=5`) 및 `opencli dcinside read`의 `http.js` 공유 구조 유지 (`ask-dc/scripts/dc.mjs:9`, `ask-dc/adapter/read.js:2,21`)

**이번 변경에 포함되지 않는 사항:**
- Cloudflare 봇 검증(Turnstile/JS 챌린지) 자동 우회, TLS 핑거프린트 위조, 캐시/대체 URL 우회 — 봇 검증 및 접근 제어 우회 금지 원칙에 따라 구현하지 않습니다.
- `write-dc` 스킬 및 글쓰기 어댑터(`adapter/write.js`) 수정 — 조회(`read`) 경로 문제와 무관합니다.

---

## Implementation Spec

### Components & Files to Touch
1. `skills/ask-dc/adapter/http.js`
   - `timing.gapMs`: 기본값 `300` → `1000` (단일 프로세스 내 요청 간격 완화).
   - `send()` (`adapter/http.js:282-288`): 응답 헤더(`cf-mitigated`, `server`, `content-type` 등 필요한 헤더 또는 소문자 맵)를 함께 반환.
   - `isChallengeResponse(response)` 헬퍼 추가:
     - `headers['cf-mitigated'] === 'challenge'` 이거나,
     - `body`에 `challenges.cloudflare.com`, `<title>Just a moment...</title>`, `id="challenge-form"`, `cf-browser-verification` 등 Cloudflare 챌린지 시그니처가 포함된 경우 `true`.
   - `request()` (`adapter/http.js:293-315`): 기본 헤더에 `Accept`, `Accept-Language` 추가. `readPost` 호출 시 해당 갤러리 목록 URL을 `Referer`로 전달.
   - `listGallery()` (`adapter/http.js:373-383`): `isChallengeResponse(response)`이면 즉시 `DcError('BLOCKED', 'Cloudflare anti-bot challenge (HTTP ...)')` 발생.
   - `readPost()` (`adapter/http.js:385-432`):
     - `if (isChallengeResponse(response))` → `throw new DcError('BLOCKED', ...)`
     - `if (response.status === 404)` → `throw new DcError('NOT_FOUND', ...)`
     - `if (response.status !== 200)` → `throw new DcError('BLOCKED', \`Post view returned HTTP \${response.status}: \${url}\`)`
     - `status === 200`일 때만 `parseViewHtml(response.body)` 호출; `null`이면 `NOT_FOUND`.
2. `skills/ask-dc/scripts/dc.mjs`
   - `read` 서브커맨드가 1개 이상의 `postUrl` positional 인자를 받도록 확장(`positionals.length >= 1`).
   - 1개 URL일 때: 기존과 동일하게 flat JSON 배열 출력 (하위 호환 100% 유지).
   - 2개 이상 URL일 때: 순차 실행(`for (const url of targets)`).
     - `BLOCKED` / `AUTH` 발생 시: 남은 URL을 호출하지 않고 즉시 중단하여 지금까지 수집된 결과와 차단 상태를 함께 반환하거나, 수집된 결과가 0건이면 기존처럼 stderr `BLOCKED` + exit code `5`로 종료.
     - `NOT_FOUND` 발생 시: 해당 글만 실패 항목으로 기록하고 다음 URL 계속 진행.
3. `skills/ask-dc/SKILL.md`
   - `## 0. 실행 환경`: 종료 코드 `5 (BLOCKED)` 대응을 "Cloudflare 등 봇 차단 시 재시도·우회 금지, 즉시 중단 및 부분 수집 보고서 전환"으로 수정.
   - `### Step 4: 핵심 게시글 선별 및 상세 본문/댓글 수집`:
     - `dc.mjs read`를 병렬 프로세스로 동시 실행하지 말 것, 다중 URL 배치 명령(`node <skill-dir>/scripts/dc.mjs read "<url1>" "<url2>" ... --comment-limit 20`)을 사용할 것 명시.
   - `## 3. 최종 출력 보고서 포맷`: `[부분 수집(본문 차단) 포맷]` 템플릿 추가 (차단 사실 명시 + 목록 기반 주요 언급 메뉴/게시글 링크 표 정리 + 외부 검색 우회 없음).
4. `skills/ask-dc/tests/http.test.mjs` & `skills/ask-dc/tests/cli.test.mjs`
   - `readPost`가 HTTP 403 Cloudflare 챌린지 HTML을 받으면 `NOT_FOUND`가 아닌 `BLOCKED`를 던지는지 테스트.
   - `readPost`가 HTTP 404 또는 200 삭제 페이지를 받으면 여전히 `NOT_FOUND`를 던지는지 테스트.
   - `dc.mjs read url1 url2 url3`에서 첫 URL이 `BLOCKED`이면 2·3번째 URL 요청을 보내지 않고 즉시 중단하는지 테스트.
   - 단일 URL `dc.mjs read url1`의 기존 출력 포맷 하위 호환성 테스트.

### Data Flow & Error Handling
- `dc.mjs list` → `listGallery()` → 200이면 목록 반환, 404면 `NOT_FOUND(4)`, Cloudflare 챌린지/비-200이면 `BLOCKED(5)`.
- `dc.mjs read <url1> [url2 ...]` → `readPost()` 순차 호출(간격 `timing.gapMs`) →
  - `NOT_FOUND`: 단건 호출 시 exit 4, 다건 호출 시 해당 항목만 `{ url, ok: false, error: { code: 'NOT_FOUND', ... } }` 기록 후 계속.
  - `BLOCKED` / `AUTH`: 즉시 루프 중단(남은 URL 미요청). 단건 호출 또는 0건 수집 시 exit 5, 부분 성공 시 `{ blocked: true, error, results }` 반환 + exit 5.
- `opencli dcinside read` (`adapter/read.js`)는 단건 `readPost()`만 호출하므로 기존 시그니처 변경 없이 개선된 `BLOCKED` 감지만 자동 상속.

### How to Test
- 오프라인 단위 테스트: `node --test skills/ask-dc/tests/*.test.mjs`
- 실제 사이트 스모크 테스트: `bash skills/ask-dc/tests/smoke.sh` (차단 환경에서는 `BLOCKED` 코드 5가 정확히 반환되는지 확인)

---

## Technical Choices
| # | Choice | Answer | Why |
|---|---|---|---|
| 7 | Cloudflare 챌린지 판별 기준 | `cf-mitigated: challenge` 헤더 또는 HTML 내 `challenges.cloudflare.com` / `<title>Just a moment...</title>` 검사 (`adapter/http.js`) **[confirmed by default]** | HTTP 403뿐 아니라 드물게 200/503으로 내려오는 챌린지 페이지도 `NOT_FOUND` 오진 없이 잡아내기 위함 (`adapter/http.js:393-394` 수정). |
| 8 | `dc.mjs read` 다중 URL 출력 형식 | 1개 URL은 기존 `[POST, COMMENT, ...]` 배열 유지, 2개 이상 URL은 `{ blocked, error?, results: [{ url, ok, rows?, error? }] }` 배치 객체 반환 (`scripts/dc.mjs:57-63`) **[confirmed by default]** | 기존 단일 URL 호출자·테스트(`tests/cli.test.mjs`)의 하위 호환을 깨지 않으면서 다건 부분 성공/차단 중단을 표현하기 위함. |
| 9 | 테스트 검증 범위 | `tests/http.test.mjs`와 `tests/cli.test.mjs`에 403 챌린지·404·배치 중단 케이스 추가 **[confirmed by default]** | 네트워크 없이 오프라인(`node --test`)으로 `NOT_FOUND` 오진 재발과 배치 즉시 중단을 보장하기 위함 (`ask-dc/SKILL.md:44`). |
