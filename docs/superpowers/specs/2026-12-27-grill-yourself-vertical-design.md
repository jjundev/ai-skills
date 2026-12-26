`/grill-yourself --vertical` 옵션을 추가해, 요구사항이 뒤섞였거나 원인이 불분명하거나 과잉 구축이 의심되는 아이디어를 설계 전에 수직적·논리적으로 진단할 수 있게 합니다.

## 요청을 이렇게 이해했습니다
| # | 요청한 내용 | 결과 |
|---|---|---|
| 1 | "grill-yourself 에 --vertical 모드를 추가하자." | `/grill-yourself --vertical <아이디어>` 실행 시 `vertical` 스킬을 연계해 문제·원인·범위를 진단하고 그 결과를 설계 표 아래 `### Vertical` 섹션과 저장되는 설계 문서에 남긴다. `--vertical` 없이 실행하면 기존과 동일하게 동작한다. |

## 따로 정하지 않아 제가 고른 것   (❓ 답변 필요)
| # | 상황 | 제 선택 | 다른 선택지 |
|---|---|---|---|
| 2 ❓ | `--vertical`이 설계 흐름에서 끼어드는 시점 | 설계에 들어가기 전(`1. Design` 시작)에 요청 자체를 1회 진단해 문제·원인·범위를 정리한 뒤 설계한다. **[confirmed]** | `--lateral`처럼 설계 중 큰 결정마다 호출(최대 2회) / 설계 전 1회와 설계 중 큰 결정을 모두 실행 |
| 3 ❓ | `vertical`이 더 작은 대안이나 핵심 `[미확인]` 원인을 짚었을 때 | 원래 요청대로 설계는 완성하되, 더 작은 대안·재정의된 문제·핵심 `[미확인]` 전제를 두 번째 표 맨 위 `❓` 행으로 올려 사용자가 바꿀 수 있게 한다. **[confirmed]** | `vertical`이 권하는 더 작은 범위로 바로 설계 방향을 바꾼다 / 핵심 원인이 `[미확인]`이면 설계를 멈추고 현장 확인 질문만 먼저 반환한다 |
| 4 ❓ | `vertical`을 누가 실행하는지 | `--lateral`과 같이 새 서브에이전트를 띄워 `vertical`을 실행한다(서브에이전트 도구가 없으면 건너뛰고 이유만 남김). **[confirmed]** | 메인 에이전트가 직접 `vertical`을 인라인으로 실행한다(서브에이전트 없이도 항상 동작) |
| 5 | 단순·명확한 요청에 `--vertical`을 붙였을 때 | 오타 수정처럼 증상·범위 의심이 없는 요청은 `vertical`을 건너뛰고 `### Vertical`에 이유를 한 줄로 남긴다. **[confirmed by default]** | `--vertical`을 붙이면 단순한 요청이어도 항상 1회 실행한다 |
| 6 | `--vertical`과 `--lateral`을 한 번에 함께 썼을 때 | 둘 다 차례로 동작한다(`--vertical`로 설계 전 문제를 정리한 뒤, 큰 결정에서 `--lateral` 적용; 표 아래 `### Vertical`, `### Lateral` 순서로 표시). **[confirmed by default]** | 둘 중 하나만 허용하고 함께 쓰면 거절한다 |
| 7 | `vertical` 결과가 `/lateral` 전환을 권했을 때(`--lateral` 미지정 시) | `--lateral`을 자동으로 켜지 않고 `### Vertical` 표에 `/grill-yourself --lateral` 재실행 제안만 적는다. **[confirmed by default]** | 전환 제안이 나오면 `--lateral` 서브에이전트까지 자동으로 이어서 실행한다 |
| 8 | 서브에이전트 실패나 `vertical` 스킬 누락 시 | 재시도하지 않고 원래 방식대로 설계를 끝낸 뒤 `### Vertical` 자리에 실행 못 한 이유를 한 줄로 적는다(분석 결과를 지어내지 않음). **[confirmed by default]** | 실패 시 오류로 설계를 중단한다 |

- **#2 참고:** 설계 전 1회로 두면 "챗봇 만들어 줘" 같은 해법 중심 요청을 설계 전에 걸러내지만, 구현 설계 도중 생기는 세부 아키텍처 분기에는 개입하지 않습니다.

**따르는 기존 규칙:** 코드 수정 금지 및 마지막에 한 번만 질문(`grill-yourself/SKILL.md:14-16`), 현재 호출 인자만 유효하고 인용문·예시·이전 실행의 옵션은 무시(`grill-yourself/SKILL.md:90-91`), `--no-docs`가 없으면 `docs/superpowers/specs/`에 설계 저장(`grill-yourself/references/docs.md:3-5`), `vertical`은 1회 실행에 기법 1개와 `[사실]`/`[가설]`/`[미확인]`·버린 가지·숫자 추정 금지 원칙 유지(`vertical/SKILL.md:27, 36-39`), `grill-yourself/SKILL.md`는 4,700바이트 이하 유지(`grill-yourself/tests/check_skill.sh:78-79`).
**포함하지 않는 것:** `vertical` 스킬 본체 수정 — 이미 그대로 호출 가능한 구조여서 변경하지 않음. 기본 실행(플래그 없음)의 자동 진단 — 명시적 opt-in인 `--vertical`에서만 동작. 과거 `plugins/ai-skills/` 미러 반영 — 해당 폴더가 저장소에서 이미 삭제됨.
5개의 기술 선택은 파일에만 적었습니다: `/Users/hyunjun_macbook_pro/.ai-skills/docs/superpowers/specs/2026-12-27-grill-yourself-vertical-design.md`

---

## Implementation spec

### Files to touch
1. `grill-yourself/SKILL.md`
   - Update `## 1. Design` (lines 21–23) to link `references/vertical.md` alongside `references/lateral.md`:
     > With `--vertical`, read [problem framing](references/vertical.md) before designing; with `--lateral`, read [outside ideas](references/lateral.md) before settling big choices.
   - Keep total file size ≤ 4,700 bytes (currently 4,600 bytes; delta ≈ +83 bytes → ~4,683 bytes).
   - Do not modify frontmatter, section order, table headers, or settle semantics.
2. `grill-yourself/references/vertical.md` (new file, ~55 lines, English to match `SKILL.md`, `references/lateral.md`, `references/docs.md`)
   - **Scope**: Applies only to a current invocation with `--vertical` (quoted/example text and prior runs do not count, per `SKILL.md:90-91`). Composes with `--lateral` (`--vertical` runs before designing; `--lateral` runs on big choices during design).
   - **Gate**: Run at most once per invocation, before drafting the design, only if the request exhibits at least one vertical symptom:
     - **Tangled / solution-first**: multiple mixed requests or a specific build/tool requested without a stated need (`issue-tree`).
     - **Unclear root cause**: symptoms described without a verified cause (`why-chain` / `branch-probe`).
     - **Unquantified impact or oversized scope**: unclear business/user cost or jumping straight into a big custom build where reuse/SaaS/PoC is plausible (`impact-frame` / `scope-cut`).
     - Clear, bounded, concrete changes (e.g., typo fix, explicitly scoped small change) skip the gate with a one-line note.
   - **Brief** (if `#4` stays fresh subagent):
     - Launch one fresh subagent with the absolute path of `[vertical](../../vertical/SKILL.md)` and:
       - the user's raw request verbatim;
       - code facts already checked with `file:line`, existing assets, and constraints;
       - any locked `#<n>=<value>` overrides.
     - Instruct the subagent to:
       - Read `vertical/SKILL.md`, pick the single best-fitting technique, read its `references/<technique>.md`, and run it to the end.
       - Never ask a question; mark unknowns explicitly as `[미확인]` (or `[unverified]`) and state hypotheses as `[가설]` (`[hypothesis]`). Never invent numbers.
       - Write no files and spawn no other agents.
       - Reply in under 300 words: technique and why; core findings tagged with `[사실]`/`[가설]`/`[미확인]` (fact/hypothesis/unverified); discarded branches; concrete reframing/scope-cut recommendation or top verification questions; optional note if `/lateral` is warranted.
     - *(If `#4` is changed to inline, the main agent executes the same single-technique loop directly without subagent delegation.)*
   - **Use the result**:
     - Check findings against the code and constraints.
     - Keep designing for the user's stated request — never silently drop or replace what the user asked for.
     - Promote any reframed problem, smaller starting scope (`scope-cut`), or design-changing `[미확인]` assumption to top `❓` rows in Table 2 (consistent with `references/lateral.md:36`).
     - If `vertical` suggests switching to `/lateral` and `--lateral` was not passed, record the suggestion in `### Vertical` without auto-running `--lateral`.
     - Findings are diagnostic input, not user approval: agreement never removes a `❓`.
   - **Show it**:
     - After the two tables (and before `### Lateral` when both flags are used), in both chat and the saved design file:
       ```markdown
       ### Vertical
       | Technique | Diagnosis | Impact on design |
       |---|---|---|
       ```
     - If nothing passed the gate, write one line explaining why instead of the table.
   - **When it cannot run**:
     - No subagent tool (when using subagent mode), no `vertical` skill, or a failed agent: do not retry. Proceed with the normal design and state the reason in one line under `### Vertical`. Never invent a technique, finding, or run.
   - **Forbidden-string constraint**: Must NOT contain any word rejected by `grill-yourself/tests/check_skill.sh:70-74` (`council`, `--viz`, `safety cap`, `Unresolved areas`, `Self-check`, `grill-viz`, `20 decisions`, `Needs you`, `Needs-you`, `### Confident`).
3. `grill-yourself/tests/check_skill.sh`
   - Add a `--vertical` check block mirroring the `--lateral` block (lines 58–68):
     - `--vertical` present in `SKILL.md`
     - `references/vertical.md` linked in `SKILL.md`
     - `references/vertical.md` exists and contains `vertical/SKILL.md`, `### Vertical`, `❓`, `#<n>=<value>`, `[미확인]` (or equivalent fact/unverified marker)
   - Keep existing 4,700-byte size budget check unchanged.
4. `grill-yourself/tests/dryrun-2026-12-27-vertical.md` (verification record)
   - Record dry-run verification cases on isolated copies following `dryrun-2026-12-22-lateral.md`:
     - `v1`: messy/build-heavy request without `--vertical` → 0 vertical runs, `references/vertical.md` unread, no `### Vertical` section.
     - `v2`: `--vertical` + trivial typo fix → gate skipped, 0 runs, 1-line note under `### Vertical`.
     - `v3`: `--vertical` + tangled/solution-first request ("사내 FAQ 챗봇 만들어줘") → 1 vertical run before designing, no mid-run questions, `### Vertical` table present, smaller-scope/unverified premise surfaced as `❓` row while still designing requested item.
     - `v4`: request quoting `"--vertical"` as example text → 0 runs.
     - `v5`: `--vertical --lateral` combined → `### Vertical` runs before design, `### Lateral` runs on a big choice, both sections rendered in order.
     - `v6`: `--vertical` when `vertical` skill folder is absent → design completes normally, 1-line failure reason under `### Vertical`, no fabricated findings.

### How to test
1. Add the new assertions to `grill-yourself/tests/check_skill.sh` first and confirm they fail before editing `SKILL.md` and `references/vertical.md`.
2. Implement `grill-yourself/SKILL.md` and `grill-yourself/references/vertical.md`.
3. Run `bash grill-yourself/tests/check_skill.sh` (expect exit 0, `SKILL.md` ≤ 4,700 bytes).
4. Run `python3 script/manage.py test` from `/Users/hyunjun_macbook_pro/.ai-skills` (expect all repo tests passing).
5. Run isolated dry-run scenarios (`v1`–`v6`) and log observed results in `grill-yourself/tests/dryrun-2026-12-27-vertical.md`.

## Technical choices
| # | Choice | Answer | Why |
|---|---|---|---|
| 9 | `grill-yourself/SKILL.md` 4,700바이트 한도 유지 여부 | 한도를 늘리지 않고 `1. Design`에 ~83바이트만 추가해 ≤ 4,700바이트 유지 **[confirmed by default]** | `grill-yourself/tests/check_skill.sh:78-79`가 4,700바이트 한도를 강제함(현재 4,600바이트). 상세 규칙은 `references/vertical.md`에 두는 것이 기존 `--lateral`·`--no-docs` 패턴과 일치함 |
| 10 | `references/vertical.md` 브리프 및 응답 상한 | `references/lateral.md:17-29`와 동일하게 절대 경로(`../../vertical/SKILL.md`), 질문 금지, 파일 쓰기·중첩 에이전트 금지, 300단어 상한 적용 **[confirmed by default]** | `grill-yourself/SKILL.md:14-16`의 읽기 전용·중간 질문 금지 원칙을 서브에이전트에도 강제하고 컨텍스트 비대화를 방지함 |
| 11 | `### Vertical` 표 열 구성 | `Technique` / `Diagnosis` / `Impact on design` 3열 표(게이트 미통과·실패 시 한 줄) **[confirmed by default]** | `references/lateral.md:41-46`의 간결한 표 형식과 일관성을 맞추되, 결정 번호(`#`) 대신 문제 진단 결과와 설계 반영(채택/`❓` 승격/메모)을 보여주기 위함 |
| 12 | 구조 검사 및 드라이런 검증 범위 | `check_skill.sh`에 `--vertical` 블록 추가 + 격리 사본 드라이런(`v1`–`v6`) 결과를 `tests/dryrun-2026-12-27-vertical.md`에 기록 **[confirmed by default]** | `grill-yourself/tests/check_skill.sh:58-68` 및 `tests/dryrun-2026-12-22-lateral.md`의 검증 관례를 동일하게 따름 |
| 13 | `grill-yourself` 내부 문서 작성 언어 | 영어(`SKILL.md`, `references/vertical.md`) **[confirmed by default]** | `grill-yourself/SKILL.md`, `references/lateral.md`, `references/docs.md`가 모두 영어이며, 실제 사용자 출력만 대화 언어를 따름(`grill-yourself/SKILL.md:40`) |
