모호한 문제나 뒤섞인 요구사항을 만났을 때 `lateral`처럼 증상을 진단하고 논리적·수직적 분석 기법 하나를 골라 실행해 주는 스킬(`vertical`)을 `~/.ai-skills/` (`~/.gemini/config/skills`의 실제 저장소)에 만듭니다.

## 요청을 이렇게 이해했어요
| # | 요청하신 내용 | 만들어질 결과 | 상태 |
|---|---|---|---|
| 1 | "이 사고방식을 lateral처럼 스킬로 설계하자." + "ai-skills/에 만들자." | `~/.ai-skills/` 저장소에 요구사항 분해·근본 원인 탐색·분기 질문·손실 환산·해법 범위 축소 사고방식을 `lateral`과 같은 방식(증상 진단 표 → 기법 선택 → 단계별 절차 → 정직성 장치)의 스킬로 구축합니다. | **[confirmed]** |

## 말씀하지 않으셔서 제가 정했어요   (❓ 답변이 필요해요)
| # | 상황 | 제가 고른 안 | 다른 선택지 | 상태 |
|---|---|---|---|---|
| 2 ❓ | 새 스킬의 이름과 슬래시 명령어를 정할 때 | `vertical` (`/vertical`, `lateral`의 수평 사고와 대칭) | `logical-thinking` / `root-cause` / `fde-frame` | **[confirmed]** |
| 3 ❓ | 스킬 폴더를 몇 개로 나눌지 정할 때 | `vertical/` 1개 폴더 안에 라우터(`SKILL.md`)와 기법별 문서(`references/*.md`)를 둠 | `lateral`처럼 라우터 1개 + 기법별 독립 폴더 5개(총 6개 스킬)로 분리 | **[confirmed]** |
| 4 ❓ | 어떤 분석 기법까지 담을지 정할 때 | 기사 흐름 전체를 덮는 5개 기법: 이슈 쪼개기(`issue-tree`), 근본 원인(`why-chain`), 분기 질문(`branch-probe`), 손실·임팩트 환산(`impact-frame`), 구축 vs 도입 범위 좁히기(`scope-cut`) | 문제 진단 3개(`issue-tree`, `why-chain`, `branch-probe`)만 포함 / 5개 + 커스텀 추가 | **[confirmed]** |
| 5 ❓ | 한 번 호출했을 때 몇 개 기법을 돌릴지 정할 때 | `lateral`처럼 한 번에 기법 1개만 깊이 실행하고, 끝나면 다음 기법이나 `/lateral` 전환을 제안 | 1→5단계를 한 번에 끝까지 파이프라인으로 실행 / 기본 1개 + `--full` 시 전체 파이프라인 | **[confirmed]** |
| 6 ❓ | 스킬이 언제 켜질지 정할 때 | `lateral`처럼 대화 중 관련 고민이 나오면 자동 호출 허용(`/vertical` 직접 호출도 가능) | `disable-model-invocation: true`로 `/vertical`을 직접 입력할 때만 실행 | **[confirmed]** |
| 7 | 어떤 문제를 다루고 어떤 요청을 거절할지 정할 때 | 비즈니스·제품·업무·AX·시스템 기획 문제 전반을 다루고, 코드 버그 디버깅(`systematic-debugging`)과 백지 창의 발산(`lateral`)은 거절하며 해당 스킬을 안내 | AX·컨설팅 과제에만 한정 / 코드 디버깅까지 포함 | **[confirmed by default]** |
| 8 | 억지 결론을 막는 정직성 장치(Honesty Mechanics)를 정할 때 | 모든 항목에 `[사실]`·`[가설]`·`[미확인]`을 표시하고, 버린 가지(`[기각]`)를 그대로 남기며, 모르는 손실 숫자는 지어내지 않고 빈칸 계산식으로 표시 | 일반 체크리스트 형태로만 출력 | **[confirmed by default]** |
| 9 | 스킬 문서 언어와 트리거 언어를 정할 때 | 본문은 한국어(핵심 프레임워크 용어 영문 병기), 트리거는 한국어·영어 모두 인식 | `lateral`처럼 전체 영문 작성 | **[confirmed by default]** |

- **#3 참고:** 독립 폴더 6개로 나누면 `/issue-tree`, `/why-chain`처럼 기법마다 슬래시 명령어가 생기지만, 매 대화마다 로드되는 전역 스킬 목록에 6개가 추가됩니다. 단일 폴더로 두면 목록은 1개만 늘어나고 필요할 때 나중에 분리할 수 있습니다.
- **#6 참고:** 자동 호출을 켜 두면 "요구사항이 꼬였어", "직접 만들지 SaaS 쓸지 모르겠어" 같은 말에도 자동으로 기법 표가 작동합니다. 원치 않는 대화에서 끼어드는 게 싫다면 명시 호출 전용이 안전합니다.

**따르는 기존 규칙:** 저장소 루트 바로 아래 `SKILL.md`가 있는 디렉터리만 관리 스킬로 인식해 전역 경로에 연결함 (`script/link.py:19-20`, `script/link.py:101-104`). `UPSTREAMS` 목록에 없는 자작 스킬은 외부 동기화 대상이 아니므로 덮어쓰이지 않음 (`script/config.py:32-94`).
**이번에 포함하지 않는 것:** `lateral/SKILL.md`에 "분석 작업이면 `vertical`을 쓰라"고 문구 추가 — `lateral`은 외부 업스트림 동기화 대상이라 수정해도 다음 `sync` 때 덮어쓰임 (`script/config.py:78-94`). `grill-yourself`에 `--vertical` 연동 플래그 추가 — 별도 기능 작업.
기술 세부 결정 4건은 설계 파일에만 있습니다: `/Users/hyunjun_macbook_pro/.gemini/config/skills/docs/superpowers/specs/2026-12-27-vertical-thinking-skill-design.md`

---

## Implementation spec

### Components and files to create
1. `vertical/SKILL.md` (router skill, target ~100–140 lines)
   - YAML frontmatter: `name: vertical`, bilingual `description` covering symptoms, triggers (한국어/영어), and explicit non-goals (code debugging, blank-page ideation).
   - **Decision Table (Symptom → Technique):**

     | 증상 (Symptom) | 기법 (Technique) |
     |---|---|
     | 요구사항·불만이 여러 개 뒤섞여 어디서부터 볼지 모름 | `issue-tree` |
     | 겉의 증상만 보이고 진짜 원인이 뭔지 모르겠음 | `why-chain` |
     | 가설은 세웠는데 현장·담당자에게 뭘 확인해야 할지 모름 | `branch-probe` |
     | 문제는 아는데 의사결정자가 왜 고쳐야 하는지 체감 못 함 | `impact-frame` |
     | 다들 거창한 자체 구축만 말하는데 작게 시작할 길이 필요함 | `scope-cut` |

   - **Routing procedure (mirrors `lateral/SKILL.md`):**
     1. Diagnose symptom against the table. If unclear, ask exactly one focused question (no interrogation).
     2. Pick exactly one technique (never run two in one pass).
     3. Read `references/<technique>.md` relative to `SKILL.md` and run its workflow inline, including all honesty mechanics.
     4. Refuse out-of-scope analytical/creative targets politely:
        - Live code bugs / failing tests → suggest `systematic-debugging`
        - Blank-page creative ideation / "ideas feel the same" → suggest `lateral`
        - Post-design technical spec verification → suggest `testing-assumptions`
   - **Condensed core loops:** short fallback summary of all 5 techniques inside `SKILL.md` in case `references/` files are unavailable.
   - **Cross-over handoff rule:** explicitly note when to pivot out of `vertical` into `/lateral` (e.g., once root cause & constraints are clear, if all candidate solutions still look identical) or into `testing-assumptions` (once a concrete plan exists and needs codebase/runtime evidence).

2. `vertical/references/issue-tree.md`
   - Workflow: Confirm messy request → Strip solutions disguised as requirements → Split into 3–5 mutually exclusive keywords/buckets (MECE) → Check overlap/gaps visibly → Identify shared spine across multiple requests → Propose next move (`why-chain` or `branch-probe`).
   - Honesty mechanics: explicitly label `[해법이 섞인 요구]`, `[중복 제거]`, `[빈틈 추정]`.

3. `vertical/references/why-chain.md`
   - Workflow: Confirm symptom(s) → Write 1st-level causes for each → Drill "why?" max 3 levels deep (stop before platitudes like "소통 부족", "문화 문제") → Mark convergent root hypothesis across symptoms → Tag every node `[사실]` / `[가설]` / `[미확인]` → Offer next move (`branch-probe`).
   - Honesty mechanics: keep `[증상일 뿐]` and `[기각된 원인]` visible; declare "아직 증거 부족" if all nodes are `[가설]`.

4. `vertical/references/branch-probe.md`
   - Workflow: State current root hypothesis → Decompose hypothesis into 3–4 mutually exclusive failure modes (e.g., 부재 / 분산 / 지연) → Draft max 5 sharp diagnostic questions where each answer points to a different fix → Add 1–2 "hidden constraint" probes (이미 시도한 것, 기존 투자 자산, 인력/예산 한계) → Present decision matrix ("답이 X면 → Y로 간다").
   - Honesty mechanics: prune vague yes/no or leading questions visibly; do not invent answers on behalf of stakeholders.

5. `vertical/references/impact-frame.md`
   - Workflow: Confirm diagnosed problem → Separate metric symptom (e.g., 오류율 10%) from business loss (비용·매출·이탈·시간) → Build transparent loss formula with explicit `[확인 필요]` blanks for missing numbers → State "아무것도 안 했을 때의 비용(Cost of Inaction)" vs "바꾸려는 목적 한 문장" → Rank highest-leverage point.
   - Honesty mechanics: **never fabricate numbers**; explicitly show every assumption and blank input needed from the owner.

6. `vertical/references/scope-cut.md`
   - Workflow: Confirm root cause + constraints + existing assets → Map candidate paths across 4 tiers (`기존 자산 재정비` / `외부 SaaS·도구 도입` / `최소 검증 PoC` / `자체 구축`) → Score each against existing investment, time-to-first-proof, and reversibility → Explicitly flag sunk-cost traps and premature custom builds → Recommend smallest credible starting slice (convergence belongs to user).
   - Honesty mechanics: call out when "직접 구축" actually wins (don't blindly force SaaS); expose trade-offs of the chosen small slice.

7. `vertical/references/worked-example.md`
   - One complete worked walkthrough (modeled cleanly on a realistic customer-support / AX case similar to the hackathon example, without proprietary data) showing `[사실]`/`[가설]` tags, pruned branches, and blank impact numbers.

### Data flow & interface
- Entry: User invokes `/vertical [problem statement]` or triggers naturally via symptom keywords.
- Internal state: Stateless Markdown prompt workflow; reads at most 2 files per turn (`vertical/SKILL.md` + 1 `references/<technique>.md`).
- Exit: Structured Markdown output containing diagnosis, executed technique output with honesty tags, and 2–3 concrete next moves (another `vertical` technique, `/lateral`, `testing-assumptions`, or stop).

### Error handling
- Missing `references/<technique>.md` → fall back to Condensed Core Loops in `vertical/SKILL.md` and notify the user.
- Ambiguous problem statement (no symptom or no target) → ask exactly 1 focused clarifying question before selecting a technique.
- Out-of-scope request (code bug, blank-page brainstorm) → refuse cleanly and name the right sibling skill.

### How to test
1. Structure & repo integration checks:
   - Run `python3 script/manage.py link --dry-run` in `/Users/hyunjun_macbook_pro/.gemini/config/skills` and verify `vertical` is detected as a managed skill.
   - Run `python3 script/manage.py test` and confirm all existing tests pass with zero regressions.
2. Behavioral / prompt smoke tests (isolated check against realistic prompts):
   - Messy multi-requirement prompt → routes to `issue-tree`, separates disguised solutions.
   - "상담 오류가 10%인데 왜인지 모르겠어" → routes to `why-chain`, tags `[가설]` vs `[사실]`.
   - "담당자 미팅 전에 뭘 물어봐야 할까" → routes to `branch-probe`, outputs mutually exclusive branch questions + decision matrix.
   - "팀장님이 이걸 왜 고쳐야 하는지 설득이 안 돼" → routes to `impact-frame`, outputs formula with `[확인 필요]` blanks instead of fabricated numbers.
   - "다들 챗봇 새로 만들자는데 부담돼" → routes to `scope-cut`, compares existing/SaaS/PoC/build.
   - "NullPointerException 원인 찾아줘" → refuses and directs to `systematic-debugging`.
   - "신규 서비스 아이디어가 다 뻔해" → refuses and directs to `lateral`.

---

## Technical choices

| # | Choice | Answer | Why | Status |
|---|---|---|---|---|
| 10 | 예시 문서(`worked-example.md`) 배치 | `vertical/references/worked-example.md` 1개 파일로 통합 제공 | 단일 폴더 구조에서 기법별 예시 5개를 따로 두면 유지보수 부담이 크고, 1개의 일관된 사례로 5개 기법의 연결 감각을 보여 주는 편이 참조 효율이 높음. | **[confirmed by default]** |
| 11 | 파일 길이·토큰 예산 | `SKILL.md` 150줄 이내, 각 기법 레퍼런스 80줄 이내 | `lateral/SKILL.md`(65줄) 및 `inversion/SKILL.md`(69줄)의 간결한 밀도를 따라 컨텍스트 낭비를 막음. | **[confirmed by default]** |
| 12 | 링크 및 테스트 검증 절차 | 구현 후 `python3 script/manage.py link --dry-run` 및 `python3 script/manage.py test` 실행 | `script/manage.py:15-26`, `script/link.py:19-20`에서 관리 스킬 인식과 전역 링크 정합성을 검증하는 공식 경로임. | **[confirmed by default]** |
| 13 | 기법별 출력 상한 | `why-chain` 최대 3단계, `issue-tree` 갈래 3~5개, `branch-probe` 질문 최대 5개 | `concept-fan/SKILL.md:56-57`("Don't climb more than twice / Don't fan more than 4")처럼 깊이와 폭에 명시적 상한을 두어야 추상적 말장난이나 질문 폭탄을 막을 수 있음. | **[confirmed by default]** |
