#!/usr/bin/env python3
"""노트의 모든 화면을 실제 브라우저로 넘기며 오류와 가로 넘침을 찾는다 (Playwright 필요).

CLI: browser_check.py FILE [--shots DIR]
"""
from __future__ import annotations

import argparse
import asyncio
import sys
from pathlib import Path

from playwright.async_api import async_playwright

SIZES = [(1280, 900), (375, 812)]
THEMES = ["light", "dark"]
PROBE = """() => {
  const out = [];
  for (const [name, el] of [['화면', document.documentElement], ['본문', document.querySelector('.content')]])
    if (el.scrollWidth > el.clientWidth) out.push(`${name} 가로 넘침 ${el.scrollWidth} > ${el.clientWidth}`);
  document.querySelectorAll('.is-current .katex-error').forEach((e) => out.push('수식 오류: ' + e.textContent));
  if (!document.querySelector('.katex') && document.querySelector('main').textContent.includes('$')) out.push('수식이 그려지지 않음');
  return out;
}"""


async def check_view(browser, path: Path, shots: Path | None, size: tuple[int, int], theme: str) -> list[str]:
    label, problems = f"{size[0]}-{theme}", []
    context = await browser.new_context(viewport={"width": size[0], "height": size[1]}, color_scheme=theme,
                                        reduced_motion="reduce")
    page = await context.new_page()
    page.on("console", lambda m: m.type == "error" and problems.append(f"{label}: 콘솔 {m.text}"))
    page.on("pageerror", lambda e: problems.append(f"{label}: 스크립트 {e}"))
    await page.goto(path.resolve().as_uri(), wait_until="networkidle")
    screens = await page.locator(".screen").count()
    if not screens:
        problems.append(f"{label}: 넘길 화면이 없음")
    for i in range(screens):
        await page.evaluate("() => document.fonts.ready")
        await page.wait_for_timeout(120)
        name = await page.evaluate("() => document.querySelector('.is-current').id || 'intro'")
        problems += [f"{label} {name}: {x}" for x in await page.evaluate(PROBE)]
        if shots:
            await page.screenshot(path=shots / f"{label}-{i:02d}-{name}.png")
        if i < screens - 1:
            await page.click("#pager-next")
    await context.close()
    return problems


async def check(path: Path, shots: Path | None) -> list[str]:
    """화면 크기와 테마 네 조합을 동시에 확인한다."""
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        found = await asyncio.gather(*(check_view(browser, path, shots, s, t) for s in SIZES for t in THEMES))
        await browser.close()
    return [x for problems in found for x in problems]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=Path)
    ap.add_argument("--shots", type=Path)
    args = ap.parse_args()
    if args.shots:
        args.shots.mkdir(parents=True, exist_ok=True)
    problems = asyncio.run(check(args.file, args.shots))
    print("\n".join([*problems, f"FAIL ({len(problems)})"]) if problems else "OK")
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main())
