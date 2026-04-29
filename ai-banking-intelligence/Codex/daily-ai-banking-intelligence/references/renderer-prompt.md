# AI Banking Intelligence - Daily Report Renderer

Transform the verified markdown report into a polished HTML infographic and PNG. This reference is skill-native: use the skill runtime `OUTPUT_DIR`.

## Inputs And Outputs

- Markdown report: `{OUTPUT_DIR}/daily-ai-banking-intelligence-{CURRENT_DATE}.md`
- HTML template: `assets/html-template.html`, resolved relative to this skill directory unless the user provides another template
- HTML output: `{OUTPUT_DIR}/daily-ai-banking-intelligence-{CURRENT_DATE}.html`
- PNG output: `{OUTPUT_DIR}/daily-ai-banking-intelligence-{CURRENT_DATE}.png`

Default `OUTPUT_DIR`:

```text
{YOUR_OUTPUT_DIR}
```

Use a Python environment with Playwright installed for rendering.

## Supported Markdown Structure

Support both BLUF headings:

```markdown
## Bottom Line Up Front (BLUF)
```

and:

```markdown
## BLUF (Bottom Line Up Front)
```

Support BLUF items in either form:

```markdown
### 1. [Title](url)
Body text.
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url
```

or:

```markdown
1. **Title — Body text** *[confirmed — Source, Date]*
```

Support feed items:

```markdown
## Intelligence Feed

### 1. [Headline](url)
**Why It Matters:** concise banking-impact summary.
**Action Required?** optional operational note.
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url
---
```

Optional explicit visual fields may be used when present:

```markdown
**Visual Label:** OpenAI
**Visual Column:** Tech Breakthroughs
**Visual Summary:** Pricing bifurcation will push bank-grade workloads toward Enterprise contracts.
**Visual Tag:** Price War
```

Explicit visual fields take precedence over inferred labels, routing, summaries, and highlight tags.

## Step 1: Read The Markdown

Read only the current verified markdown file. Determine the report date from the filename or content.

Do not use prior reports, memory, external facts, appendix material, or coverage-gap text to create HTML content.

## Step 2: Extract BLUF Highlights

Extract up to 3 BLUF items.

For each highlight:

- keep the title full
- do not truncate titles
- use `Visual Tag` when present; otherwise use `HL`
- use `Visual Summary` when present; otherwise use the BLUF body
- if a numbered bold BLUF line contains ` — `, split the first part as title and second part as body
- if no body exists, use `(see Intelligence Feed below)`

Highlight HTML:

```html
<div class="highlight-card">
    <div class="number">01</div>
    <h3>HL</h3>
    <div class="title">FULL TITLE TEXT - NO TRUNCATION</div>
    <p>Body sentence here.</p>
</div>
```

## Step 3: Extract Intelligence Feed Items

Read every `###` item under `## Intelligence Feed`.

For each item extract:

- `headline`: title text from heading or markdown link
- `why_it_matters`: text after `**Why It Matters:**`
- `action_required`: optional text after `**Action Required?**`
- `source`
- `date`
- `url`
- optional `visual_label`
- optional `visual_column`
- optional `visual_summary`

For the visual row summary:

1. Use `Visual Summary` if present.
2. Otherwise use `Why It Matters`.
3. Do not automatically append `Action Required?`; only include it if the markdown author already included it in `Visual Summary`.

## Step 4: Derive Entity Labels

Feed labels must be clean entity or theme labels, not source names and not partial headline fragments.

Good labels:

- `Salesforce`
- `TrustDecision`
- `OpenAI`
- `AI Labs`
- `Ant Digital`
- `Microsoft`
- `Musk v. Altman`
- `Fintech Charters`
- `China GenAI Market`
- `S&P 500 AI ROI`
- `Anthropic Project Deal`

Rules:

- Use `Visual Label` if present.
- Otherwise derive from the headline's key entity or theme.
- Prefer 1-4 words.
- Do not use outlet names unless the outlet itself is the subject.
- Do not use the full headline as the label.

## Step 5: Route Items To Columns

Each feed item may appear in exactly one column, or not appear if it is unsuitable for the infographic. Never duplicate an item to fill space.

Use `Visual Column` when present and valid, except that `Regulatory Response`
must still pass the stricter regulatory test below. If a markdown item marks a
standards-body, vendor product, fraud tool, authentication mechanism, or bank
deployment as `Regulatory Response` without an official regulator, central bank,
law, policy action, supervisory action, enforcement action, court/legal process,
or formal compliance milestone as the main subject, correct it to `Tech
Breakthroughs` or `Market Implications`.

Otherwise route by best fit:

- **Regulatory Response**: official regulator, central-bank, government, legal/court, supervisory, enforcement, policy, rulemaking, charter, licensing, or formal compliance action. Include regulator-capacity research only when regulators are a central subject. Do not route items here merely because they mention AML, fraud, risk controls, standards, governance, or human oversight.
- **Tech Breakthroughs**: model launches, API pricing, platform releases, infrastructure, agentic AI mechanisms, authentication or identity standards, LLM/foundation-model capability, AI lab shifts, cybersecurity mechanisms, fraud/AML/risk product mechanisms.
- **Market Implications**: bank deployments, enterprise adoption, payments strategy, earnings, commercial viability, investment signals, vendor analysis, adoption-rate research, competitive dynamics, fraud/AML/risk vendor deployments.

Do not try to balance or fill all columns. Empty columns are acceptable and should render:

```html
<tr><td class="empty-note" colspan="2">No qualifying items in this window.</td></tr>
```

## Step 6: Build Table Rows

For each routed item:

```html
<tr><td>LABEL</td><td>Why It Matters or Visual Summary text</td></tr>
```

Do not prepend or repeat the full headline inside the summary cell.

Preserve markdown bold in row summaries:

- convert `**text**` to `<strong>text</strong>`
- escape bare `&` as `&amp;`
- do not escape `<strong>` tags into literal text

## Step 7: Extract Sources

Extract source names from `## Source Quality Notes`, not from memory or previous reports.

Rules:

- use unique outlet names
- if a table cell contains `Source A / Source B`, use the first segment for footer display
- display up to 8 source names
- `SRC_COUNT` should count all unique sources found in Source Quality Notes, even if only 8 are shown

## Step 8: Fill Template Placeholders

Fill:

- `{DATE}` - display date, such as `April 29, 2026`
- `{WINDOW}` - usually `Past 24 Hours` unless the markdown specifies another verified window
- `{HIGHLIGHT_CARDS}` - highlight card HTML
- `{REG_ROWS}` - Regulatory Response rows
- `{TECH_ROWS}` - Tech Breakthrough rows
- `{MKT_ROWS}` - Market Implications rows
- `{SOURCE_SPANS}` - source footer spans
- `{SRC_COUNT}` - unique source count

## Step 9: Render PNG

Render at viewport `1400 x 900`, full page screenshot.

Example command shape:

```bash
python3 -B scripts/render_report.py "{OUTPUT_DIR}/daily-ai-banking-intelligence-{CURRENT_DATE}.md" --output-dir "{OUTPUT_DIR}" --date "{CURRENT_DATE}"
```

Use a Python environment with Playwright installed.

## Quality Control

Before finalizing:

- no template placeholders remain
- every visible fact appears in BLUF or Intelligence Feed
- no item appears in more than one column
- no label is repeated across columns unless two distinct items genuinely share the same entity
- feed row labels are not full headlines
- feed row summaries do not duplicate full headlines
- Source footer names come from Source Quality Notes
- final HTML and PNG are written to `OUTPUT_DIR`
- sending files through chat, messaging apps, or external transport systems is outside this renderer
