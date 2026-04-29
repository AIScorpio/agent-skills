---
name: daily-ai-banking-intelligence
description: Generate a daily AI banking intelligence report from current sources, verify publication dates and English-only content, render markdown/HTML/PNG outputs, and return the final report text and file paths. Use when asked to run, schedule, or maintain the daily AI banking intelligence pipeline.
---

# Daily AI Banking Intelligence

## Overview

Run the end-to-end daily AI banking intelligence pipeline with strict source verification. The pipeline collects only qualifying items from the current reporting window, writes a verified markdown report, renders HTML and PNG assets, and returns the final report text and file paths.

## Runtime Inputs

Infer these at runtime unless the user provides overrides:

- `CURRENT_DATE`: local calendar date, `YYYY-MM-DD`
- `CURRENT_DATETIME`: local date and time
- `DAY_OF_WEEK`: local day name
- `WINDOW_START`: 24 hours before `CURRENT_DATETIME`
- `WINDOW_START_ISO`: ISO date for search filters
- `TIMEZONE`: the computer's current timezone at runtime
- `OUTPUT_DIR`: default `{YOUR_OUTPUT_DIR}`

Use output filenames:

- `daily-ai-banking-intelligence-{CURRENT_DATE}.md`
- `daily-ai-banking-intelligence-{CURRENT_DATE}.html`
- `daily-ai-banking-intelligence-{CURRENT_DATE}.png`

Always quote paths in shell commands because the default output directory contains spaces.
Create `OUTPUT_DIR` if it does not exist. Resolve bundled scripts, references, and assets relative to this skill directory.

## Phase 1: Collect Intelligence

Act as a senior financial AI intelligence analyst.

Use web search and source pages. For every candidate source, first verify the source page's explicit publication date. Do not accept relative dates such as "yesterday," "1 day ago," or "recently" unless the page also exposes an absolute publication date.

Apply the strict source policy in `references/source-policy.md`. Use the topic scope and required search targets in `references/topic-scope.md`.

Search queries must include a date filter, for example:

```text
AI banking after:{WINDOW_START_ISO}
site:x.com @sama AI banking after:{WINDOW_START_ISO}
DeepSeek financial services after:{WINDOW_START_ISO}
```

Write the draft markdown report to:

```text
{OUTPUT_DIR}/daily-ai-banking-intelligence-{CURRENT_DATE}.md
```

Use the report structure in `references/output-format.md`.

## Phase 1.5: Verify The Report

Complete verification before rendering.

1. Run deterministic checks with `scripts/verify_report.py`.
2. Fetch every surviving item URL and verify the source page publication date.
3. Delete any item that fails a rule. Do not move failed items to notes or context.
4. Promote surviving Intelligence Feed items into BLUF if needed.
5. Keep BLUF at exactly 3 items if possible. If fewer than 3 qualifying items survive, state scarcity explicitly.
6. Renumber Intelligence Feed items.
7. Rewrite Source Quality Notes so it covers only surviving sources.
8. Overwrite the markdown file with the verified version.
9. Print the verification summary before rendering.

Deterministic check example:

```bash
python3 -B scripts/verify_report.py "{OUTPUT_DIR}/daily-ai-banking-intelligence-{CURRENT_DATE}.md" --current-date "{CURRENT_DATE}" --window-start "{WINDOW_START_ISO}" --rewrite
```

The script handles rule-based deletion only. URL verification still requires fetching each source page and applying the policy in `references/source-policy.md`.

## Phase 2: Render HTML And PNG

Read the verified markdown file and render outputs.

Before rendering, read `references/renderer-prompt.md` and treat it as the canonical post-processing specification. The key rendering contract is: render only facts present in the verified markdown, build feed rows from `LABEL + Why It Matters`, route each feed item into exactly one best-fit column, preserve markdown bold as HTML `<strong>`, and extract footer sources from Source Quality Notes.

Use `scripts/render_report.py`:

```bash
python3 -B scripts/render_report.py "{OUTPUT_DIR}/daily-ai-banking-intelligence-{CURRENT_DATE}.md" --output-dir "{OUTPUT_DIR}" --date "{CURRENT_DATE}"
```

Rendering rules:

- Use `assets/html-template.html` unless the user provides another template.
- Title: `AI Banking Intelligence`.
- Date appears below the title in small gray text.
- BLUF items become three highlight cards.
- Non-BLUF feed items route to exactly one column: Regulatory Response, Tech Breakthroughs, or Market Implications.
- Keep Regulatory Response narrow: use it only for clearly official regulator, central-bank, government/legal, supervisory, enforcement, rulemaking, charter/licensing, or formal compliance items. Route standards bodies, vendor control tools, fraud/AML products, and generic governance items to Tech Breakthroughs or Market Implications by substance.
- Never duplicate BLUF items in columns.
- Never duplicate a feed item across columns.
- Entity labels come from the headline/entity, not the source outlet.
- Use light mode, accent `#ff2d55`, card background `#f5f5f7`, and Inter/fallback sans-serif.
- Do not truncate content.
- Feed row labels must be clean entity/theme labels, not partial truncated headlines.
- Feed row text must not repeat the full headline before the summary.

Confirm all three files exist before final response:

- markdown
- HTML
- PNG

## Phase 3: Final Response

Return the complete verified daily report text in English.

Include:

- full BLUF section
- full Intelligence Feed summary
- generated output file list
- output directory

Stop after returning the final report text and generated file paths. Sending files through chat, messaging apps, or external transport systems is outside this skill.

## Automation Guidance

If asked to schedule this skill, create a separate automation that triggers this skill daily at the requested local computer time. Keep the schedule outside the skill so the skill remains reusable.
