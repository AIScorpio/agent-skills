#!/usr/bin/env python3
"""Parse and route verified daily AI banking report items for the renderer."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path


COLUMNS = ("Regulatory Response", "Tech Breakthroughs", "Market Implications")
HEADING_RE = re.compile(r"^###\s+(?:\d+\.\s*)?(?P<title>.+?)\s*$")
NUMBERED_RE = re.compile(r"^\d+\.\s+(?P<title>.+?)\s*$")
LINK_RE = re.compile(r"\[(?P<label>[^\]]+)\]\((?P<url>[^)]+)\)")
DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
FIELD_RE = re.compile(r"^\*{1,2}(?P<name>[^:*]+?\??):?\*{1,2}\s*(?P<value>.*)$")


@dataclass
class Item:
    title: str
    url: str
    body: str
    source: str
    date: str
    label: str
    entity: str
    summary_html: str
    why_html: str
    column: str | None = None
    tag: str = "HL"


def strip_markdown(text: str) -> str:
    text = re.sub(r"\[(.*?)\]\((.*?)\)", r"\1", text)
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"\*(.*?)\*", r"\1", text)
    return text.strip()


def inline_markdown_to_html(text: str) -> str:
    text = re.sub(r"\[(.*?)\]\((.*?)\)", r"\1", text.strip())
    text = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*(.*?)\*", r"\1", text)
    return re.sub(r"&(?![A-Za-z]+;|#\d+;|#x[0-9A-Fa-f]+;)", "&amp;", text)


def plain_sentence(text: str) -> str:
    return " ".join(strip_markdown(text).split())


def canonical_column(value: str) -> str | None:
    normalized = value.strip().lower()
    for column in COLUMNS:
        if normalized == column.lower():
            return column
    return None


def item_search_text(item: Item) -> str:
    text = f"{item.title} {item.body} {item.summary_html} {item.label} {item.source}"
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", strip_markdown(text)).lower()


def matches_any(text: str, patterns: tuple[str, ...]) -> bool:
    return any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)


def is_clear_regulatory_response(item: Item) -> bool:
    """Return true only for clearly official regulatory/legal/supervisory items."""

    text = item_search_text(item)
    authority_patterns = (
        r"\bregulators?\b",
        r"\bregulatory agenc(?:y|ies)\b",
        r"\bcentral banks?\b",
        r"\bcftc\b",
        r"\bsec\b",
        r"\bfederal reserve\b",
        r"\bfed\b",
        r"\bbank of england\b",
        r"\bboe\b",
        r"\bfca\b",
        r"\bpra\b",
        r"\bhkma\b",
        r"\bsfc\b",
        r"\bpboc\b",
        r"\bpeople's bank of china\b",
        r"\bcsrc\b",
        r"\bcbirc\b",
        r"\bocc\b",
        r"\bfdic\b",
        r"\btreasury\b",
        r"\bmas\b",
        r"\bbis\b",
        r"\bfsb\b",
        r"\becb\b",
        r"\beuropean central bank\b",
        r"\beuropean commission\b",
        r"\bgovernment\b",
        r"\bministry\b",
        r"\bdepartment of\b",
    )
    formal_action_patterns = (
        r"\bsupervis(?:e|ion|ory|or)\b",
        r"\benforcement\b",
        r"\brulemaking\b",
        r"\bmarket surveillance\b",
        r"\bregistration applications?\b",
        r"\bcharters?\b",
        r"\blicens(?:e|ed|ing)\b",
        r"\bapproved by\b",
        r"\bcourt\b",
        r"\bjudge\b",
        r"\bjury\b",
        r"\blawsuit\b",
        r"\btrial\b",
        r"\bsettlement\b",
        r"\blaw\b",
        r"\bbill\b",
        r"\bact\b",
        r"\bwhite paper\b",
        r"\bguidance\b",
        r"\bconsultation\b",
    )
    if matches_any(text, authority_patterns):
        return True
    return matches_any(text, formal_action_patterns)


def blocks_by_section(markdown: str) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {"bluf": [], "feed": []}
    current: str | None = None
    current_block: list[str] = []

    def flush() -> None:
        nonlocal current_block
        if current in sections and current_block:
            sections[current].append("\n".join(current_block).strip())
        current_block = []

    for line in markdown.splitlines():
        lower = line.strip().lower()
        if lower.startswith("## "):
            flush()
            if "bluf" in lower or "bottom line up front" in lower:
                current = "bluf"
            elif lower.startswith("## intelligence feed"):
                current = "feed"
            else:
                current = None
            continue

        starts_item = line.startswith("### ") or bool(NUMBERED_RE.match(line.strip()))
        if current in sections and starts_item:
            flush()
            current_block = [line]
            continue

        if current in sections and current_block:
            current_block.append(line)

    flush()
    return sections


def split_heading(line: str) -> tuple[str, str, str]:
    heading_match = HEADING_RE.match(line)
    heading = heading_match.group("title") if heading_match else line.strip()
    numbered_match = NUMBERED_RE.match(heading)
    if numbered_match:
        heading = numbered_match.group("title")

    url = ""
    link_match = LINK_RE.search(heading)
    if link_match:
        title = link_match.group("label")
        url = link_match.group("url")
    else:
        bracketed = re.match(r"^\[(?P<title>.+)\]$", heading.strip())
        title = bracketed.group("title") if bracketed else heading

    bold_match = re.search(r"\*\*(?P<bold>.+?)\*\*", title)
    if bold_match:
        title = bold_match.group("bold")

    return plain_sentence(title), url, heading


def split_bluf_title_body(title: str) -> tuple[str, str]:
    for separator in (" — ", "; "):
        if separator in title:
            left, right = title.split(separator, 1)
            return plain_sentence(left), plain_sentence(right)
    return title, ""


def parse_fields(lines: list[str]) -> tuple[list[str], dict[str, list[str]], str, str]:
    body_lines: list[str] = []
    fields: dict[str, list[str]] = {}
    source = ""
    date = ""
    active: str | None = None

    for raw_line in lines:
        line = raw_line.strip()
        if not line or line == "---":
            active = None
            continue

        date_match = DATE_RE.search(line)
        if date_match:
            date = date_match.group(1)

        confirmed = re.search(r"confirmed\s+[-—]\s*(?P<source>.*?)(?:,\s*Date:|\])", line, re.IGNORECASE)
        if confirmed:
            if not source:
                source = plain_sentence(confirmed.group("source"))
            active = None
            continue

        field_match = FIELD_RE.match(line)
        if field_match:
            name = field_match.group("name").strip().lower()
            value = field_match.group("value").strip()
            active = name
            fields.setdefault(name, [])
            if value:
                fields[name].append(value)
            if name == "source":
                source = plain_sentence(value.split("|", 1)[0])
            continue

        if active:
            fields.setdefault(active, []).append(line)
        else:
            body_lines.append(line)

    return body_lines, fields, source, date


def field_text(fields: dict[str, list[str]], *names: str) -> str:
    for name in names:
        values = fields.get(name.lower())
        if values:
            return " ".join(values).strip()
    return ""


def parse_item(block: str, section: str) -> Item | None:
    lines = [line for line in block.splitlines() if line.strip()]
    if not lines:
        return None

    title, url, raw_heading = split_heading(lines[0])
    heading_body = ""
    if section == "bluf":
        title, heading_body = split_bluf_title_body(title)

    body_lines, fields, source, date = parse_fields(lines[1:])
    body = " ".join(plain_sentence(line) for line in body_lines if plain_sentence(line))
    if heading_body and not body:
        body = heading_body

    why = field_text(fields, "why it matters")
    visual_summary = field_text(fields, "visual summary")
    summary_source = visual_summary or why or body or "(see Intelligence Feed below)"
    summary_html = inline_markdown_to_html(summary_source)
    why_html = inline_markdown_to_html(why) if why else ""

    visual_label = plain_sentence(field_text(fields, "visual label"))
    label = visual_label or extract_label(title, body)
    visual_column = canonical_column(field_text(fields, "visual column"))
    visual_tag = plain_sentence(field_text(fields, "visual tag")) or "HL"

    return Item(
        title=title,
        url=url,
        body=body,
        source=source,
        date=date,
        label=label,
        entity=label,
        summary_html=summary_html,
        why_html=why_html,
        column=visual_column,
        tag=visual_tag,
    )


def extract_label(title: str, body: str = "") -> str:
    text = f"{title} {body}"
    patterns = (
        ("Musk v. Altman", r"\bmusk\b.*\baltman\b|\bopenai trial\b"),
        ("Altman AGI Warning", r"\baltman\b.*\bagi warning\b|\bpost-agi\b"),
        ("China GenAI Market", r"\bchina\b.*\bgenai\b|\bchina\b.*\bgenerative ai\b"),
        ("S&P 500 AI ROI", r"\bs&p 500\b.*\bai\b|\bai roi\b"),
        ("Fintech Charters", r"\bfintech\b.*\bcharter"),
        ("AI Labs", r"\bai talent\b|\bspinoff labs\b|\bai labs\b"),
        ("Goldman Sachs", r"\bgoldman sachs\b"),
        ("Microsoft", r"\bmicrosoft\b"),
        ("OpenAI", r"\bopenai\b|\bchatgpt\b"),
        ("Salesforce", r"\bsalesforce\b|\bagentforce\b"),
        ("TrustDecision", r"\btrustdecision\b"),
        ("Ant Digital", r"\bant digital\b|\bagentar\b"),
        ("Ant Group", r"\bant group\b"),
        ("SC Ventures", r"\bsc ventures\b|\bstandard chartered\b|\bagenpay\b"),
        ("DeepSeek", r"\bdeepseek\b"),
        ("ByteDance", r"\bbytedance\b|\bdoubao\b"),
        ("Alibaba", r"\balibaba\b|\bqwen\b"),
        ("Tencent", r"\btencent\b"),
        ("Baidu", r"\bbaidu\b|\bernie\b"),
        ("Cambridge", r"\bcambridge\b"),
        ("Circle", r"\bcircle\b"),
        ("Backbase", r"\bbackbase\b"),
        ("Amber International", r"\bamber international\b"),
        ("Synpulse", r"\bsynpulse\b"),
    )
    lowered = text.lower()
    for label, pattern in patterns:
        if re.search(pattern, lowered, re.IGNORECASE):
            return label

    candidate = re.split(r"\s+[—-]\s+|:|,|;", title, maxsplit=1)[0].strip()
    candidate = re.sub(r"\b([A-Za-z]+)'s\b", r"\1", candidate)
    words = candidate.split()
    if len(words) <= 4:
        return candidate or "Market"

    entity_words: list[str] = []
    for word in words:
        cleaned = word.strip("'\"()")
        if len(entity_words) >= 3:
            break
        if cleaned[:1].isupper() or cleaned.isupper() or re.search(r"\d", cleaned):
            entity_words.append(cleaned)
        elif entity_words:
            break
    return " ".join(entity_words) or " ".join(words[:3])


def route_column(item: Item) -> str:
    if item.column and item.column != "Regulatory Response":
        return item.column
    if is_clear_regulatory_response(item):
        return "Regulatory Response"
    if item.column == "Regulatory Response":
        return route_non_regulatory_column(item)

    return route_non_regulatory_column(item)


def route_non_regulatory_column(item: Item) -> str:
    text = item_search_text(item)
    title = item.title.lower()

    if any(term in title for term in ("forecast leak", "chatgpt go", "plus tier", "agi warning", "ai talent exodus", "spinoff labs")):
        return "Tech Breakthroughs"
    if any(term in title for term in ("genai market", "ai roi", "earnings", "money20/20", "agentar", "payment project", "payments")):
        return "Market Implications"

    scores = {
        "Tech Breakthroughs": score_terms(
            text,
            {
                "agentic": 3,
                "agent authentication": 3,
                "authentication": 3,
                "identity": 2,
                "protocol": 2,
                "standard": 2,
                "delegated": 2,
                "permission": 2,
                "rule mining": 3,
                "model": 2,
                "api": 2,
                "pricing": 2,
                "price": 1,
                "token": 2,
                "cache": 2,
                "flops": 3,
                "llm": 2,
                "foundation": 2,
                "gpt": 2,
                "claude": 2,
                "gemini": 2,
                "qwen": 2,
                "deepseek": 2,
                "doubao": 2,
                "ernie": 2,
                "platform release": 3,
                "product launch": 2,
                "cyber": 2,
                "infrastructure": 2,
                "spinoff": 2,
                "lab": 1,
                "fraud detection": 2,
                "aml": 1,
                "risk rules": 2,
            },
        ),
        "Market Implications": score_terms(
            text,
            {
                "bank": 2,
                "financial institution": 2,
                "deployment": 3,
                "adoption": 3,
                "enterprise": 2,
                "production": 2,
                "partnership": 2,
                "payments": 3,
                "payment": 3,
                "lending": 2,
                "earnings": 3,
                "revenue": 2,
                "roi": 3,
                "investment": 2,
                "funding": 2,
                "valuation": 2,
                "market": 1,
                "commercial": 2,
                "vendor": 2,
                "forecast": 2,
                "contract": 2,
                "procurement": 2,
            },
        ),
    }

    if scores["Tech Breakthroughs"] >= scores["Market Implications"]:
        return "Tech Breakthroughs"
    return "Market Implications"


def score_terms(text: str, weighted_terms: dict[str, int]) -> int:
    return sum(weight for term, weight in weighted_terms.items() if term in text)


def source_quality_sources(markdown: str) -> list[str]:
    in_table = False
    sources: list[str] = []
    for line in markdown.splitlines():
        lower = line.strip().lower()
        if lower.startswith("## source quality notes"):
            in_table = True
            continue
        if in_table and lower.startswith("## "):
            break
        if not in_table or not line.strip().startswith("|"):
            continue
        cells = [strip_markdown(cell).strip() for cell in line.strip().strip("|").split("|")]
        if not cells or set(cells[0]) <= {"-"} or cells[0].lower() in {"source", "#"}:
            continue
        source_cell = cells[1] if cells[0].isdigit() and len(cells) > 1 else cells[0]
        source = source_cell.split("/", 1)[0].strip()
        if source and source.lower() != "source" and source not in sources:
            sources.append(source)
    return sources


def parse_report(markdown: str) -> dict[str, object]:
    sections = blocks_by_section(markdown)
    bluf = [item for block in sections["bluf"] if (item := parse_item(block, "bluf"))]
    feed = [item for block in sections["feed"] if (item := parse_item(block, "feed"))]

    columns: dict[str, list[Item]] = {column: [] for column in COLUMNS}
    bluf_titles = {item.title for item in bluf}
    seen_feed: set[str] = set()

    for item in feed:
        if item.title in bluf_titles or item.title in seen_feed:
            continue
        seen_feed.add(item.title)
        item.column = route_column(item)
        columns[item.column].append(item)

    sources = source_quality_sources(markdown)
    if not sources:
        sources = sorted({item.source for item in [*bluf, *feed] if item.source})

    return {
        "bluf": [asdict(item) for item in bluf],
        "columns": {column: [asdict(item) for item in items] for column, items in columns.items()},
        "sources": sources[:8],
        "source_count": len(sources),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    print(json.dumps(parse_report(args.report.read_text(encoding="utf-8")), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
