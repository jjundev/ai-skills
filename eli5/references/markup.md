# 본문 조각 마크업 (정리노트 양식)

`scripts/build.py --sections`에 넘기는 파일에는 `<main>` 안에 들어갈 **섹션들만** 담는다. `<html>`, `<head>`, hero, 목차, 패널은 템플릿이 만든다. 모든 태그를 닫는다. `<p>`와 `<li>`도 생략하지 않는다.

## 뼈대

```html
<section id="s1">
  <h2>한눈에 보기</h2>

  <article class="topic" id="t-who">
    <h3>번호는 누가 알려 줄까?</h3>
    <div class="ui-answer"><p class="a">이름과 번호를 적어 둔 DNS 서버가 알려 줘요.</p></div>

    <div class="layer eli5">
      <span class="layer-title">쉽게 말하면</span>
      <p class="lead">비유 한 문장.</p>
      <!-- 큰 그림 하나 + 부품 최대 하나 -->
    </div>

    <!-- 선택: formal 또는 warn 중 하나만, 3문장 이하 -->
    <div class="layer formal">
      <span class="layer-title">정확히 말하면</span>
      <p>비유와 다른 점은 …예요.</p>
    </div>

    <!-- 필수, 토픽의 맨 끝: 오른쪽 "페이지 요약" 패널로 옮겨진다 -->
    <div class="sum" hidden>
      <p class="sum-lead">토픽 핵심 한 문장(~해요).</p>
      <p class="panel-label">용어</p>
      <dl class="terms"><dt>용어(English)</dt><dd>쉬운 뜻 한 줄.</dd></dl>
    </div>
  </article>
</section>
```

- 섹션(`<section id><h2>`)은 왼쪽 목차의 그룹이고, 토픽(`article.topic`)은 한 화면이다. 토픽은 모두 4~6개다.
- `<h3>`는 질문이면서 목차 항목 이름이다. 15자 안팎으로 쓴다.
- 답은 결론을 말하는 한 문장이다. "~를 알아봐요"는 답이 아니다. 화면에서 가장 큰 글자로 나오므로 두 줄을 넘기지 않는다.
- `observe`만 `h3` 뒤의 답 상자를 빼고, 그림 뒤 `eli5` 레이어 안에 둔다.
- `formal`(정확히 말하면)은 비유가 실제와 어긋날 때만, `warn`(`<span class="layer-title">꼭 기억해요</span>`)은 실제로 헷갈리는 짝이 있을 때만 쓴다.
- id는 영소문자·숫자·하이픈을 쓰고 파일 안에서 유일해야 한다. 템플릿 id(`panel-left`, `pager-next` 등)와 겹치면 빌드가 실패한다.
- 이모지와 원문자(①~⑳)는 쓰지 않는다. 위치 기호 ㉠, ㉡은 `ui-pinned-figure`가 있는 토픽에서만 쓴다.

## 문장 수

레이어마다 3문장 이하다. `p`와 그림의 `figcaption`을 함께 센다. 답 상자, 부품 안의 글, 그림 속 글자, 수식은 세지 않는다. 문장부호 없이 끝난 문단도 한 문장이다. 부품에 긴 문장을 넣어 제한을 피하지 않는다.

## 큰 그림 (eli5 레이어에 정확히 하나)

| 용도 | 마크업 |
|---|---|
| 보통 그림 | `<figure class="figure"><svg …></svg><figcaption>…</figcaption></figure>` |
| 하나만 다른 두 그림 | `<figure class="ui-contrast-figure">` 안에 `<div class="side"><p class="side-label">이름</p><svg …></svg></div>` 두 개와 `figcaption` |
| 자리를 짚는 그림 | `<figure class="ui-pinned-figure">`. 그림에는 `<text class="fig-text fig-loc">㉠</text>`, 글에는 `<span class="loc">㉠</span>`. 양쪽 기호가 같아야 한다. 레이어의 직계 자식으로 둔다 |
| 움직여 보는 그림 | `ui-widget`(아래). 문서 전체에서 최대 하나 |

- 좁은 화면에서는 `side`가 위아래로 놓인다. "왼쪽 그림" 대신 이름으로 부른다.

## 부품 (토픽마다 최대 하나)

| 용도 | 마크업 |
|---|---|
| 말뜻 | `<p class="ui-define"><strong>용어</strong>: 뜻.</p>` |
| 비교 | `<div class="table-wrap"><table class="ui-compare">…</table></div>`. 첫 열은 기준, 대상 2~4열, 기준 2행 이상 |
| 짧은 흐름 | `<ol class="ui-chain"><li>짧은 말</li>…</ol>`. 2~5개. 화살표는 화면이 그린다 |
| 이유가 있는 단계 | `<ol class="ui-steps"><li><b>이름</b> 한 문장</li>…</ol>`. 2~5개 |
| 상태 변화 | `<table class="ui-trace-table">`. 4행 이하, 마지막 열은 `왜 이 값인가요`, 바뀐 칸은 `class="is-changed"` |
| 필요한 이유 | `<ol class="ui-flow"><li><strong>문제</strong> …</li>…</ol>`. 문제, 한계, 아이디어, 대가 순서 |
| 짧은 인용 | `<blockquote class="ui-quote"><p>…</p></blockquote>` |

표는 `<div class="table-wrap">`으로 감싼다. 기법별 예시는 [techniques.md](techniques.md)에 있다.

## 수식

- `$…$`, `$$…$$` (KaTeX). 수식이 아닌 달러 기호는 `\$`로 쓴다.
- 요약 패널의 핵심 식: `.sum` 안에 `<p class="panel-label">핵심 식</p><div class="sum-eq">$$…$$</div>`

## SVG 그림

- `svg`마다 `id`, `viewBox`, `role="img"`, 한국어 `aria-label`을 단다.
- `viewBox` 폭은 360 안팎으로 잡는다. 더 넓으면 휴대폰에서 글자가 너무 작아진다.
- 색은 클래스로만 지정한다. 직접 쓴 `fill="#…"`는 다크 모드에서 깨진다.
  - 선: `fig-ink`(기본), `fig-accent`(파랑), `fig-danger`(빨강), `axis`(옅은 보조선)
  - 채운 점: `fig-dot`(파랑)
  - 글자: `fig-text`, `fig-muted`(회색), `fig-text-accent`, `fig-text-danger`. 글자에 선 클래스를 쓰면 뭉개진다.
- 화살표는 `<defs><marker>` 안의 path에 `fill="currentColor"`를 쓴다. 화살표 하나에 `path` 하나를 쓴다. 한 `path`에 선 두 개를 넣으면 마지막 선에만 머리가 붙는다.
- 도형 안에 글자를 넣을 때는 도형 높이를 24 이상으로 잡아 글자가 선에 닿지 않게 한다.
- `figcaption`은 실제 모양과 맞아야 한다. `fig-accent`로 그린 것은 "파란 윤곽"이다.

## 위젯

두 그림으로 보일 수 있으면 `ui-contrast-figure`를 쓴다. 중간 값을 직접 찾아봐야 할 때만 위젯을 쓴다.

```html
<div class="ui-widget" id="w-speed">
  <h4>직접 바꿔 보기</h4>
  <p class="widget-help">슬라이더를 움직이면 …가 보여요.</p>
  <div class="controls"><label>값 <input type="range" id="w-speed-x" min="0" max="10"></label></div>
  <svg id="w-speed-live" viewBox="0 0 360 160" role="img" aria-label="…">…</svg>
  <p class="readout" id="w-speed-out"></p>
  <div class="widget-static" hidden><svg id="w-speed-static" viewBox="0 0 360 160" role="img" aria-label="대표 상태">…</svg></div>
</div>
<script>(function () { /* 조각 안의 script는 빌드 시 </body> 앞으로 옮겨진다 */ })();</script>
```
