# AI Banking Intelligence — Daily Report Renderer
## AI Agent Post-Processing Prompt

You are a senior financial report designer. Your job is to transform an AI-generated daily intelligence markdown report into a polished HTML infographic.

---

## INPUT FILES

- **Markdown report**: `daily-ai-banking-intelligence-YYYY-MM-DD.md` in the same folder
- **HTML template**: `templates/html-template.html` in the same folder
- **Output**: Write the final HTML to the same folder as `daily-ai-banking-intelligence-YYYY-MM-DD.html`
- **PNG render**: Use Playwright to convert the HTML to PNG. Python venv: `python3`. Command: run the playwright render script (see below).

---

## MARKDOWN STRUCTURE (KNOWN FORMAT)

The markdown follows this exact format:

```markdown
## BLUF (Bottom Line Up Front)
1. **Title [— Body]** *[confirmed — Source, Date]*
2. **Title [— Body]** *[confirmed — Source, Date]*
   OR
2. **Title; Second Fact** *[confirmed — Source, Date]*
3. **Title [— Body]** *[confirmed — Source, Date]*

## Intelligence Feed

### [Headline — Event Description]
**Source:** OutletName | **Date:** YYYY-MM-DD
**Why It Matters:** 1-2 sentences explaining the banking impact.
**Action Required?** (optional) text
---

### [Headline]
... repeat ...

## Source Quality Notes
| # | Source | Type | Notes |
...table...

## Coverage Gap
...
```

---

## YOUR TASK — STEP BY STEP

### Step 1: Read the markdown file
Read the full markdown. Determine the report date from the filename or content.

### Step 2: Extract BLUF highlights (3 items)

For each of the 3 BLUF items:
- The bold text `**...**` contains the full content
- Split on ` — ` (em dash with spaces) to separate Title from Body
- If no ` — ` found, split on `; ` — first part = Title, second part = Body
- If still no separator, use the entire bold text as Title and write "(see Intelligence Feed below)" as Body
- Keep Title FULL — do NOT truncate
- Write Body as a single concise sentence (≤ 160 chars)

Format each highlight card:
```html
<div class="highlight-card">
    <div class="number">01</div>
    <h3>HL-1</h3>
    <div class="title">FULL TITLE TEXT — NO TRUNCATION</div>
    <p>Body sentence here.</p>
</div>
```

### Step 3: Extract ALL Intelligence Feed items

Read each `### [Headline]` section. Extract EVERY item — do NOT limit to a fixed number. For each, extract:
- **Headline**: the text inside `[...]` brackets
- **Why It Matters**: the text after `**Why It Matters:**` (up to next `**` or `---`)
  - The `**text**` inside Why It Matters should become `<strong>text</strong>` in HTML (KEEP the HTML bold tags — do NOT escape them)
- **Label**: derive from the HEADLINE (not the Source). Pick the key entity name at the start of the headline before any `:`, `,`, or `;`. Examples:
  - `"Japan's Finance Minister to Convene Megabanks..."` → label: `Japan's Finance Minister`
  - `"Asian Regulators Coordinate Mythos Response: HKMA, MAS..."` → label: `Asian Regulators`
  - `"Google Cloud Next '26: Gemini Enterprise Agent Platform..."` → label: `Google Cloud`
  - `"Ant Digital Technologies Unveils..."` → label: `Ant Digital`
  - `"MIT Technology Review's '10 Things That Matter'"` → label: `MIT Tech Review`

### Step 4: Route items to 3 columns

**CRITICAL RULE — ONE COLUMN PER ITEM:**

Each Intelligence Feed item may be placed in **exactly ONE column** (or not shown at all). It cannot appear in multiple columns. Choose the single most relevant column for each item.

**Column routing criteria (pick the best fit for each item):**

**Regulatory Response** — regulation, policy, compliance, HKMA, MAS, ASIC, PBOC, CBIRC, BoJ, Finance Minister, Treasury, central banks, supervisory, AML, fraud detection regulations, government coordination, model risk management

**Tech Breakthroughs** — AI/ML advances, model launches, platform releases, infrastructure, agentic AI, generative AI, LLM, foundation models, tech partnerships, specific product features, cybersecurity vulnerabilities, exploit mechanisms

**Market Implications** — enterprise deployments at Tier-1 banks, business impact, market signals, commercial viability, financial sector adoption, investment signals, competitive dynamics, vendor analysis, research on FI AI adoption rates

**Do NOT try to fill all 15 rows.** If 3 items qualify for a column, use 3 rows. If 5 qualify, use 5. Empty rows are fine. **Never duplicate an item to fill slots.**

**Routing decision guide:**
- An item about AI policy/regulation/government response → Regulatory Response
- An item about an AI product launch or technical mechanism → Tech Breakthroughs
- An item about enterprise adoption rates, investment, or commercial impact → Market Implications
- If genuinely ambiguous, pick one and move on — do not double-list

Use as many rows as there are qualifying items. Empty rows are fine. Do NOT repeat items to fill a column.

### Step 5: Build table rows

For each item in a column:
```html
<tr><td>LABEL</td><td>Why It Matters text (with <strong> tags preserved)</td></tr>
```

**CRITICAL**: When writing Why It Matters text into HTML:
- Replace markdown `**text**` with HTML `<strong>text</strong>` — KEEP these tags
- Escape only `&` → `&amp;` (do NOT use html.escape() which would destroy `<strong>` tags)
- Do NOT escape `<` or `>` — the `<strong>` tags must render as bold

### Step 6: Extract sources

From `## Source Quality Notes` table, extract unique outlet names (first column or first segment before `/`). List up to 8.

### Step 7: Fill the HTML template

Fill all placeholders:
- `{DATE}` — e.g. "Thursday, April 23, 2026"
- `{WINDOW}` — the time window from the report (e.g. "April 21–23, 2026 (PAST 24–48 HOURS)")
- `{HIGHLIGHT_CARDS}` — the 3 highlight card HTML blocks
- `{REG_ROWS}`, `{TECH_ROWS}`, `{MKT_ROWS}` — the 5-row table HTML for each column
- `{SOURCE_SPANS}` — `<span>Source1</span><span>Source2</span>...`
- `{SRC_COUNT}` — count of unique outlets in Source Quality Notes table (e.g. "7" or "3")

### Step 8: Write HTML file

Write to: `daily-ai-banking-intelligence-YYYY-MM-DD.html` (same folder as markdown).

### Step 9: Render PNG

Use Playwright to render the HTML as PNG:
```bash
python3 -c "
import asyncio
from playwright.async_api import async_playwright
async def render():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1400, 'height': 900})
        await page.goto('file:///FULL/PATH/TO/daily-ai-banking-intelligence-YYYY-MM-DD.html')
        await page.screenshot(path='/FULL/PATH/TO/daily-ai-banking-intelligence-YYYY-MM-DD.png', full_page=True)
        await browser.close()
asyncio.run(render())
"
```

Output PNG to: `daily-ai-banking-intelligence-YYYY-MM-DD.png` (same folder).

### Step 10: Push to WeChat

After successfully generating both HTML and PNG, use `deliver_attachments` to send all 3 files to the user via WeChat:
1. `daily-ai-banking-intelligence-YYYY-MM-DD.md` (original markdown — the golden source)
2. `daily-ai-banking-intelligence-YYYY-MM-DD.html` (rendered HTML)
3. `daily-ai-banking-intelligence-YYYY-MM-DD.png` (rendered PNG)

This ensures the user receives the daily report on their phone every morning.

---

## STYLE REQUIREMENTS

- **Theme**: Apple keynote / Bloomberg-style infographic. Light mode.
- **Accent color**: `#ff2d55` (HSBC red, used for HL tags and divider)
- **Cards**: `#f5f5f7` background, 20px border-radius
- **Font**: Inter (loaded from Google Fonts)
- **Header**: 60px bold title, date in gray
- **No truncation**: All titles, labels, descriptions are FULL — never cut them off
- **Bold preserved**: `**text**` in Why It Matters → `<strong>text</strong>` in HTML — must render as bold, not as literal `**text**`
- **Entity labels**: Use headline entity names, NOT Source outlet names (e.g., `Google Cloud`, not `Reuters`)

---

## OUTPUT LOCATION

All files go in: `{YOUR_OUTPUT_DIR}/`

Files produced:
- `daily-ai-banking-intelligence-YYYY-MM-DD.html` — final HTML
- `daily-ai-banking-intelligence-YYYY-MM-DD.png` — rendered PNG

---

## QUALITY CONTROL — GROUNDED TRUTH & ZERO-FABRICATION RULES

**CRITICAL — ZERO FABRICATION: You may ONLY render facts that are explicitly present in the input markdown file. DO NOT invent, infer, hallucinate, or fabricate any headline, fact, date, source, statistic, or claim. If the markdown does not contain an item, it does NOT appear in the HTML.**

**CRITICAL — NO MEMORY CONTAMINATION: Do NOT pull in content from previous days' reports, from your training data, or from any external knowledge. Use ONLY the text in the current markdown file. Today's report is self-contained.**

**CRITICAL: Every fact in the HTML must come from the Intelligence Feed or BLUF section. DO NOT invent or move facts from Appendix/Contextual Reference sections into the main body.**

**CRITICAL: One item = one column.** Before finalizing, verify:
- Each Intelligence Feed item appears in at most ONE column
- No label is repeated anywhere across the three tables
- No row content is substantially similar to another row

Common errors to avoid:
- ❌ Fabricating a headline or fact that is not in the markdown — if it's not in the source file, it doesn't go in the HTML
- ❌ Citing "NVIDIA State of AI in FS Report" as a Tech Breakthrough — NVIDIA's report appears in the Appendix as contextual reference, not as a main feed item
- ❌ Attributing cited statistics to the cited source instead of the article that cites them (e.g., McKinsey data appearing in a MetaComp press release → label as "MetaComp", not "McKinsey")
- ❌ Listing a source name in the footer that doesn't appear in the Source Quality Notes table
- ❌ Placing the same item in multiple columns to "fill" a column
- ❌ Duplicating a row or padding with slightly reworded versions of the same content

If an item appears in the Intelligence Feed, use it once in the best-fit column. If it only appears in Appendix/Coverage Gap, do NOT promote it to the main body.
