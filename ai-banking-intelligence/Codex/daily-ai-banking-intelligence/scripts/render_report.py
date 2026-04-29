#!/usr/bin/env python3
"""Render the verified daily AI banking markdown report to HTML and PNG."""

from __future__ import annotations

import argparse
import asyncio
import html
import datetime as dt
from pathlib import Path

from route_items import parse_report


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TEMPLATE = ROOT / "assets" / "html-template.html"


def card_html(item: dict[str, str], index: int) -> str:
    title = html.escape(item.get("title", ""))
    body = html.escape(item.get("body") or item.get("summary_html", ""))
    tag = html.escape(item.get("tag") or "HL")
    return f"""
            <div class="highlight-card">
                <div class="number">{index:02d}</div>
                <h3>{tag}</h3>
                <div class="title">{title}</div>
                <p>{body}</p>
            </div>
    """


def row_html(item: dict[str, str]) -> str:
    label = html.escape(item.get("label") or item.get("entity") or "Market")
    summary = item.get("summary_html") or html.escape(item.get("body", ""))
    return f"""
                    <tr>
                        <td>{label}</td>
                        <td>{summary}</td>
                    </tr>
    """


def rows_html(items: list[dict[str, str]]) -> str:
    if not items:
        return '<tr><td class="empty-note" colspan="2">No qualifying items in this window.</td></tr>'
    return "\n".join(row_html(item) for item in items)


def source_spans(sources: list[str]) -> str:
    return "\n".join(f"                <span>{html.escape(source)}</span>" for source in sources)


def display_date(value: str) -> str:
    try:
        parsed = dt.date.fromisoformat(value)
    except ValueError:
        return value
    return parsed.strftime("%B %-d, %Y")


def render_html(report_path: Path, output_dir: Path, date: str, template_path: Path) -> Path:
    parsed = parse_report(report_path.read_text(encoding="utf-8"))
    template = template_path.read_text(encoding="utf-8")

    bluf = parsed["bluf"][:3]
    highlights = "\n".join(card_html(item, idx) for idx, item in enumerate(bluf, start=1))

    columns = parsed["columns"]
    replacements = {
        # Current infographic template placeholders.
        "{DATE}": display_date(date),
        "{WINDOW}": "Past 24 Hours",
        "{HIGHLIGHT_CARDS}": highlights,
        "{REG_ROWS}": rows_html(columns["Regulatory Response"]),
        "{TECH_ROWS}": rows_html(columns["Tech Breakthroughs"]),
        "{MKT_ROWS}": rows_html(columns["Market Implications"]),
        "{SOURCE_SPANS}": source_spans(parsed.get("sources", [])),
        "{SRC_COUNT}": str(parsed["source_count"]),
        # Backward-compatible placeholders for older bundled templates.
        "{{TITLE}}": "AI Banking Intelligence",
        "{{DATE}}": display_date(date),
        "{{HIGHLIGHTS}}": highlights,
        "{{REGULATORY_ITEMS}}": rows_html(columns["Regulatory Response"]),
        "{{TECH_ITEMS}}": rows_html(columns["Tech Breakthroughs"]),
        "{{MARKET_ITEMS}}": rows_html(columns["Market Implications"]),
        "{{SOURCE_COUNT}}": str(parsed["source_count"]),
    }

    html_text = template
    for key, value in replacements.items():
        html_text = html_text.replace(key, value)

    output_dir.mkdir(parents=True, exist_ok=True)
    html_path = output_dir / f"daily-ai-banking-intelligence-{date}.html"
    html_path.write_text(html_text, encoding="utf-8")
    return html_path


async def screenshot(html_path: Path, png_path: Path) -> None:
    try:
        from playwright.async_api import async_playwright
    except ImportError as exc:
        raise RuntimeError("Playwright is required to render PNG output") from exc

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        await page.goto(html_path.resolve().as_uri())
        await page.screenshot(path=str(png_path), full_page=True)
        await browser.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--date", required=True)
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument("--skip-png", action="store_true")
    args = parser.parse_args()

    html_path = render_html(args.report, args.output_dir, args.date, args.template)
    png_path = args.output_dir / f"daily-ai-banking-intelligence-{args.date}.png"

    if not args.skip_png:
        asyncio.run(screenshot(html_path, png_path))

    print(f"HTML: {html_path}")
    if not args.skip_png:
        print(f"PNG: {png_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
