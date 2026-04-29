#!/usr/bin/env python3
"""Deterministic markdown checks for the daily AI banking report."""

from __future__ import annotations

import argparse
import datetime as dt
import re
from dataclasses import dataclass
from pathlib import Path


DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
MONTH_ONLY_RE = re.compile(
    r"(?:\bDate\s*:\s*)?(?:20\d{2}-\d{2}\b|"
    r"\b(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|"
    r"Dec(?:ember)?)\s+20\d{2}\b)",
    re.IGNORECASE,
)
CHINESE_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
ITEM_HEADING_RE = re.compile(r"^###\s+(.+?)\s*$")

BANNED_RETROSPECTIVE = (
    "weekly",
    "this week",
    "monthly",
    "wrap-up",
    "wrap up",
    "round-up",
    "roundup",
    "recap",
    "in 5 stories",
    "in 10 stories",
)

CONTEXTUAL_LOOPHOLES = (
    "outside window",
    "included as context",
    "contextual reference",
    "contextual item",
    "used as context",
)


@dataclass
class Block:
    start: int
    end: int
    heading: str
    text: str
    section: str


@dataclass
class Finding:
    block: Block
    code: str
    reason: str


def parse_date(value: str) -> dt.date:
    return dt.date.fromisoformat(value)


def accepted_dates(current_date: dt.date) -> set[dt.date]:
    return {current_date, current_date - dt.timedelta(days=1)}


def find_blocks(lines: list[str]) -> list[Block]:
    blocks: list[Block] = []
    section = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            section = line.strip()
            i += 1
            continue

        if not ITEM_HEADING_RE.match(line):
            i += 1
            continue

        start = i
        i += 1
        while i < len(lines) and not lines[i].startswith("### ") and not lines[i].startswith("## "):
            i += 1
        end = i
        blocks.append(
            Block(
                start=start,
                end=end,
                heading=line.strip(),
                text="".join(lines[start:end]),
                section=section,
            )
        )
    return blocks


def month_only_without_full_date(text: str) -> bool:
    if DATE_RE.search(text):
        return False
    return bool(MONTH_ONLY_RE.search(text))


def first_date(text: str) -> dt.date | None:
    match = DATE_RE.search(text)
    if not match:
        return None
    try:
        return parse_date(match.group(1))
    except ValueError:
        return None


def check_block(block: Block, current_date: dt.date, window_start: dt.date | None) -> Finding | None:
    text = block.text
    lower = text.lower()

    if CHINESE_RE.search(text):
        return Finding(block, "1d", "Chinese characters present")

    if any(term in lower for term in BANNED_RETROSPECTIVE):
        return Finding(block, "1e", "retrospective or aggregation language")

    if any(term in lower for term in CONTEXTUAL_LOOPHOLES):
        return Finding(block, "1f", "contextual loophole language")

    if month_only_without_full_date(text):
        return Finding(block, "1c", "month-only date")

    date_value = first_date(text)
    if date_value is None:
        return Finding(block, "1a", "missing explicit YYYY-MM-DD date")

    allowed = accepted_dates(current_date)
    if date_value not in allowed:
        return Finding(block, "1b", f"date {date_value.isoformat()} is not today or yesterday")

    if window_start and date_value < window_start:
        return Finding(block, "1b", f"date {date_value.isoformat()} is before window start")

    return None


def remove_blocks(lines: list[str], findings: list[Finding]) -> list[str]:
    failed_ranges = {(finding.block.start, finding.block.end) for finding in findings}
    output: list[str] = []
    i = 0
    while i < len(lines):
        matching = next((end for start, end in failed_ranges if start == i), None)
        if matching is not None:
            i = matching
            continue
        output.append(lines[i])
        i += 1
    return renumber_intelligence_feed(output)


def renumber_intelligence_feed(lines: list[str]) -> list[str]:
    in_feed = False
    count = 1
    output: list[str] = []

    for line in lines:
        if line.startswith("## "):
            in_feed = line.strip().lower() == "## intelligence feed"
            output.append(line)
            continue

        if in_feed and line.startswith("### "):
            title = re.sub(r"^###\s+\d+\.\s*", "", line).strip()
            output.append(f"### {count}. {title}\n")
            count += 1
            continue

        output.append(line)

    return output


def summarize(total: int, findings: list[Finding], kept: int) -> str:
    lines = [
        "VERIFICATION SUMMARY",
        f"Total items before deterministic verification: {total}",
        f"Items deleted (rule-based): {len(findings)}",
    ]

    for finding in findings:
        title = finding.block.heading.replace("###", "").strip()
        lines.append(f"- {finding.code}: {title} - {finding.reason}")

    lines.extend(
        [
            "Items deleted (URL verification): pending manual/tool verification",
            f"Items kept after deterministic verification: {kept}",
            "Items flagged [UNVERIFIED]: pending manual/tool verification",
            "BLUF replenished: pending manual/tool verification",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--current-date", required=True, help="YYYY-MM-DD local date")
    parser.add_argument("--window-start", help="YYYY-MM-DD or ISO datetime")
    parser.add_argument("--rewrite", action="store_true", help="overwrite the report after deleting failed items")
    args = parser.parse_args()

    current_date = parse_date(args.current_date)
    window_start = None
    if args.window_start:
        window_start = parse_date(args.window_start[:10])

    lines = args.report.read_text(encoding="utf-8").splitlines(keepends=True)
    blocks = find_blocks(lines)
    findings = [
        finding
        for block in blocks
        if (finding := check_block(block, current_date, window_start)) is not None
    ]

    if args.rewrite and findings:
        args.report.write_text("".join(remove_blocks(lines, findings)), encoding="utf-8")

    print(summarize(len(blocks), findings, len(blocks) - len(findings)))
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
