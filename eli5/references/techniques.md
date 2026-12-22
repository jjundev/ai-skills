# 본문 작성 기법

화면마다 질문의 답이 어떤 모양인지 보고 기법 하나를 고른다. 주제 분야가 아니라 답의 모양으로 고른다.

| 답에 필요한 모양 | 기법 | 큰 그림 | 함께 쓸 수 있는 부품(최대 하나) |
|---|---|---|---|
| 뜻 하나를 알면 끝남 | `define` | `figure` | `ui-define` |
| 둘 이상을 구별함 | `compare` | `figure`, `ui-contrast-figure` | `ui-compare` |
| 일이 차례로 이어짐 | `chain` | `figure` | `ui-chain`, `ui-steps` |
| 같은 것의 상태가 바뀜 | `trace` | `figure`(출발 상태) | `ui-trace-table` |
| 차이를 눈으로 봐야 이해됨 | `observe` | `ui-contrast-figure`, `ui-widget` | 없음 |
| 그림의 자리를 알아야 함 | `locate` | `ui-pinned-figure` | `ui-steps` |
| 왜 필요한지 설득함 | `motive` | `figure`, `ui-contrast-figure` | `ui-flow` |

- 단계마다 다른 대상이 나오면 `chain`, 같은 대상의 값이 바뀌면 `trace`다.
- 서로 다른 대상을 견주면 `compare`, 한 대상에서 조건 하나만 바꾸면 `observe`다.
- 식을 유도해야 하는 주제는 결과가 뜻하는 바만 말로 쓴다. 맞는 기법이 없으면 `define`을 쓴다.
- 부품은 그림만으로 부족할 때만 더한다. 그림이 보여 준 것을 부품이나 글로 되풀이하지 않는다.

아래 예시는 `eli5` 레이어만 보인다. `observe` 말고는 레이어 앞에 답 상자가 온다. 뼈대는 [markup.md](markup.md)에 있다.

## `define`
**언제:** 낯선 말 하나의 뜻을 알면 질문이 풀린다.
1. 일상에서 같은 일을 하는 물건을 든다.
2. 그 물건과 이 말을 가르는 점 하나를 그림에 보인다.
3. 이름을 `ui-define`으로 붙인다.

질문 "캐시가 뭘까?", 답 "자주 쓰는 것을 가까이 두는 작은 자리예요."

```html
<div class="layer eli5"><span class="layer-title">쉽게 말하면</span>
<p class="lead">매일 쓰는 가위는 창고가 아니라 책상 서랍에 둬요.</p>
<figure class="figure"><svg id="fig-cache" viewBox="0 0 360 140" role="img" aria-label="나와 가까운 작은 서랍, 멀리 있는 큰 창고"><circle class="fig-ink" cx="40" cy="60" r="16"/><path class="fig-ink" d="M20 104C20 84 60 84 60 104"/><rect class="fig-accent" x="100" y="66" width="60" height="38" rx="4"/><path class="fig-accent" d="M122 85H138"/><path class="fig-ink" d="M250 104V46L300 20L350 46V104Z"/><path class="axis" d="M168 90H242" stroke-dasharray="4 5"/><text class="fig-text" x="40" y="128" text-anchor="middle">나</text><text class="fig-text-accent" x="130" y="128" text-anchor="middle">서랍(캐시)</text><text class="fig-text" x="300" y="128" text-anchor="middle">창고</text></svg><figcaption>서랍은 작지만 손이 바로 닿아요.</figcaption></figure>
<p class="ui-define"><strong>캐시</strong>: 자주 쓰는 값을 가까운 곳에 잠깐 복사해 둔 자리예요.</p>
</div>
```

## `compare`
**언제:** 둘 이상이 헷갈리고, 가르는 기준을 알면 풀린다.
1. 둘을 같은 장면 속의 두 물건으로 바꾼다.
2. 가장 크게 다른 점 하나를 그림으로 보인다.
3. 기준이 둘 이상이면 `ui-compare`에 짧은 말로 채운다. 칸을 문장으로 다시 읽지 않는다.

질문 "쿠키와 세션은 뭐가 다를까?", 답 "쿠키는 손님이 들고 있고, 세션은 가게가 들고 있어요."

```html
<div class="layer eli5"><span class="layer-title">쉽게 말하면</span>
<p class="lead">카페 도장 카드는 내 지갑에, 단골 장부는 카페에 있어요.</p>
<figure class="figure"><svg id="fig-cookie" viewBox="0 0 360 130" role="img" aria-label="손님이 든 도장 카드와 가게가 둔 단골 장부"><circle class="fig-ink" cx="50" cy="42" r="16"/><path class="fig-ink" d="M28 92C28 66 72 66 72 92"/><rect class="fig-accent" x="88" y="52" width="58" height="36" rx="4"/><circle class="fig-dot" cx="104" cy="70" r="4"/><circle class="fig-dot" cx="117" cy="70" r="4"/><path class="fig-ink" d="M220 92V44H330V92Z M212 44L226 22H324L338 44Z"/><rect class="fig-danger" x="254" y="54" width="42" height="30" rx="2"/><path class="fig-danger" d="M275 54V84"/><text class="fig-text-accent" x="117" y="112" text-anchor="middle">도장 카드</text><text class="fig-text-danger" x="275" y="112" text-anchor="middle">단골 장부</text></svg><figcaption>적힌 곳이 손님 쪽인지 가게 쪽인지가 달라요.</figcaption></figure>
<div class="table-wrap"><table class="ui-compare"><thead><tr><th>기준</th><th>쿠키</th><th>세션</th></tr></thead><tbody><tr><th>두는 곳</th><td>내 브라우저</td><td>서버</td></tr><tr><th>내가 고칠 수 있나</th><td>있음</td><td>없음</td></tr></tbody></table></div>
</div>
```

## `chain`
**언제:** 앞일이 끝나야 뒷일이 시작된다.
1. 무엇이 있어야 시작되는지 말한다.
2. 그림에 왼쪽에서 오른쪽으로 흐름을 그린다.
3. 짧은 말로 충분하면 `ui-chain`, 단계마다 이유가 필요하면 `ui-steps`를 쓴다. 둘 다 5개까지다.

질문 "로그인하면 무슨 일이 생길까?", 답 "맞는 사람인지 확인하고 출입증을 줘요."

```html
<div class="layer eli5"><span class="layer-title">쉽게 말하면</span>
<p class="lead">놀이공원 입구에서 표를 보여 주면 손목 띠를 채워 줘요.</p>
<figure class="figure"><svg id="fig-login" viewBox="0 0 360 120" role="img" aria-label="표를 내고 확인받은 뒤 손목 띠를 받는 흐름"><defs><marker id="fig-login-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="currentColor"/></marker></defs><rect class="fig-ink" x="20" y="34" width="70" height="40" rx="4"/><path class="fig-ink" d="M72 34V74" stroke-dasharray="3 4"/><rect class="fig-ink" x="145" y="22" width="70" height="64" rx="4"/><path class="fig-accent" d="M164 54L176 66L198 42"/><ellipse class="fig-accent" cx="305" cy="54" rx="34" ry="20"/><ellipse class="fig-accent" cx="305" cy="54" rx="24" ry="12"/><path class="fig-ink" d="M98 54H137" marker-end="url(#fig-login-arrow)"/><path class="fig-ink" d="M223 54H263" marker-end="url(#fig-login-arrow)"/><text class="fig-text" x="55" y="108" text-anchor="middle">비밀번호</text><text class="fig-text" x="180" y="108" text-anchor="middle">확인</text><text class="fig-text-accent" x="305" y="108" text-anchor="middle">출입증</text></svg><figcaption>다음부터는 출입증만 보여 주면 돼요.</figcaption></figure>
<ol class="ui-chain"><li>비밀번호를 냄</li><li>서버가 확인함</li><li>출입증을 받음</li></ol>
</div>
```

## `trace`
**언제:** 물건 하나가 단계마다 어떻게 달라지는지 따라가야 답이 나온다.
1. 출발할 때의 모습을 그림으로 보인다.
2. `ui-trace-table`에 한 줄씩 바뀐 모습과 이유를 쓴다. 출발까지 4행 이하다.
3. 바뀐 칸에 `class="is-changed"`를 붙인다. 이유에는 이 단계에서 일어난 일만 쓴다.

질문 "되돌리기를 누르면 무엇이 사라질까?", 답 "가장 나중에 한 일부터 사라져요."

```html
<div class="layer eli5"><span class="layer-title">쉽게 말하면</span>
<p class="lead">접시를 쌓아 두면 맨 위 접시부터 꺼내게 돼요.</p>
<figure class="figure"><svg id="fig-undo" viewBox="0 0 360 120" role="img" aria-label="글쓰기 접시 위에 색칠 접시가 놓인 더미"><path class="fig-ink" d="M122 100H238L254 72H106Z"/><path class="fig-accent" d="M122 64H238L254 36H106Z"/><path class="axis" d="M80 106H280"/><text class="fig-text" x="180" y="91" text-anchor="middle">글쓰기</text><text class="fig-text-accent" x="180" y="55" text-anchor="middle">색칠</text><text class="fig-muted" x="180" y="24" text-anchor="middle">맨 위</text></svg><figcaption>글을 쓰고 색을 칠한 뒤의 모습이에요.</figcaption></figure>
<div class="table-wrap"><table class="ui-trace-table"><thead><tr><th>한 일</th><th>남은 접시</th><th>왜 이 값인가요</th></tr></thead><tbody><tr><td>출발</td><td>글쓰기, 색칠</td><td>두 가지 일을 했어요.</td></tr><tr><td>되돌리기</td><td class="is-changed">글쓰기</td><td>색칠이 맨 위에 있었어요.</td></tr><tr><td>되돌리기</td><td class="is-changed">없음</td><td>글쓰기만 남아 있었어요.</td></tr></tbody></table></div>
</div>
```

## `observe`
**언제:** 말보다 눈으로 먼저 봐야 "아하" 한다. 이 기법만 답을 그림 뒤에 둔다.
1. 무엇은 그대로 두고 무엇만 바꿨는지 먼저 말한다.
2. 두 그림의 크기와 눈금을 똑같이 맞춘다. 중간 값을 직접 찾아야 할 때만 `ui-widget`을 쓴다.
3. 그림 뒤에 `p.a`만 든 `ui-answer`를 둔다. `h3` 뒤의 답 상자는 뺀다.

질문 "사진을 줄이면 왜 흐릿해질까?", 답 "그림을 채우는 칸이 줄어들기 때문이에요."

```html
<div class="layer eli5"><span class="layer-title">쉽게 말하면</span>
<p class="lead">같은 언덕을 타일로 만들고, 타일 크기만 바꿔 볼게요.</p>
<figure class="ui-contrast-figure">
<div class="side"><p class="side-label">작은 타일 12개</p><svg id="fig-tiles-many" viewBox="0 0 200 100" role="img" aria-label="작은 계단이 이어져 언덕처럼 보이는 모양"><path class="axis" d="M10 90H190"/><path class="fig-accent" d="M10 90V80H25V65H40V50H55V38H70V28H85V22H115V28H130V38H145V50H160V65H175V80H190V90"/></svg></div>
<div class="side"><p class="side-label">큰 타일 3개</p><svg id="fig-tiles-few" viewBox="0 0 200 100" role="img" aria-label="큰 계단 세 개로 된 네모난 모양"><path class="axis" d="M10 90H190"/><path class="fig-accent" d="M10 90V65H70V22H130V65H190V90"/></svg></div>
<figcaption>언덕의 크기는 같고 타일 크기만 달라요.</figcaption></figure>
<div class="ui-answer"><p class="a">그림을 채우는 칸이 줄어들기 때문이에요.</p></div>
</div>
```

## `locate`
**언제:** 어디를 말하는지 짚어 주지 않으면 설명을 따라올 수 없다.
1. 그림을 먼저 그리고, 짚을 자리 2~4곳에만 ㉠, ㉡을 붙인다.
2. `figcaption`에 자리 이름을 한 줄로 적는다.
3. 글이나 `ui-steps`는 자리를 짚으며 시작한다. "위 그림에서"라고 쓰지 않는다.

질문 "집 인터넷은 어디로 나갈까?", 답 "공유기를 거쳐 통신사로 나가요."

```html
<div class="layer eli5"><span class="layer-title">쉽게 말하면</span>
<figure class="ui-pinned-figure"><svg id="fig-router" viewBox="0 0 360 120" role="img" aria-label="집 안의 휴대폰에서 공유기를 지나 집 밖 통신사로 이어지는 길"><path class="fig-ink" d="M20 108V46L110 12L200 46V108Z"/><rect class="fig-ink" x="50" y="62" width="20" height="34" rx="3"/><rect class="fig-accent" x="134" y="76" width="44" height="18" rx="3"/><path class="fig-accent" d="M142 76V60M170 76V60"/><path class="fig-ink" d="M290 100V44H340V100Z M302 58H312M302 72H312M320 58H330M320 72H330"/><path class="axis" d="M76 84H128M184 84H284" stroke-dasharray="4 5"/><text class="fig-text fig-loc" x="60" y="56" text-anchor="middle">㉠</text><text class="fig-text fig-loc" x="156" y="54" text-anchor="middle">㉡</text><text class="fig-text fig-loc" x="315" y="36" text-anchor="middle">㉢</text></svg><figcaption><span class="loc">㉠</span> 휴대폰 · <span class="loc">㉡</span> 공유기 · <span class="loc">㉢</span> 통신사</figcaption></figure>
<p class="lead">공유기는 아파트 우편실처럼 집 안팎의 편지를 모아서 나눠요.</p>
<ol class="ui-steps"><li><span class="loc">㉠</span>이 편지를 써서 공유기에 맡겨요.</li><li><span class="loc">㉡</span>이 우리 집 주소를 적어 밖으로 보내요.</li><li><span class="loc">㉢</span>이 받아서 먼 곳까지 날라요.</li></ol>
</div>
```

## `motive`
**언제:** "왜 필요할까?"에 답한다. 첫 화면은 보통 이 기법이다.
1. 없을 때 곤란한 장면을 그림으로 보인다.
2. 가장 쉬운 방법이 어디서 막히는지 말한다.
3. 아이디어와 대가를 함께 말한다. 네 단계를 다 보여야 할 때만 `ui-flow`를 쓴다.

질문 "로드밸런서는 왜 필요할까?", 답 "한 곳에만 몰린 손님을 나눠 주려는 거예요."

```html
<div class="layer eli5"><span class="layer-title">쉽게 말하면</span>
<p class="lead">안내원이 없는 식당에서는 모두 문 앞 자리로만 몰려요.</p>
<figure class="figure"><svg id="fig-crowd" viewBox="0 0 360 120" role="img" aria-label="손님이 몰린 식탁 하나와 비어 있는 식탁 두 개"><rect class="fig-danger" x="40" y="44" width="60" height="34" rx="4"/><rect class="fig-ink" x="170" y="44" width="60" height="34" rx="4"/><rect class="fig-ink" x="280" y="44" width="60" height="34" rx="4"/><circle class="fig-dot" cx="28" cy="48" r="6"/><circle class="fig-dot" cx="28" cy="70" r="6"/><circle class="fig-dot" cx="112" cy="48" r="6"/><circle class="fig-dot" cx="112" cy="70" r="6"/><circle class="fig-dot" cx="52" cy="32" r="6"/><circle class="fig-dot" cx="70" cy="32" r="6"/><circle class="fig-dot" cx="88" cy="32" r="6"/><text class="fig-text-danger" x="70" y="106" text-anchor="middle">붐비는 식탁</text><text class="fig-text" x="255" y="106" text-anchor="middle">빈 식탁</text></svg><figcaption>한 식탁만 바쁘고 나머지는 놀고 있어요.</figcaption></figure>
<ol class="ui-flow"><li><strong>문제</strong> 손님이 한 식탁에 몰려요.</li><li><strong>한계</strong> 식탁을 키워도 언젠가는 또 꽉 차요.</li><li><strong>아이디어</strong> 안내원이 빈 식탁으로 나눠 보내요.</li><li><strong>대가</strong> 안내원이 쉬면 아무도 못 들어가요.</li></ol>
</div>
```
