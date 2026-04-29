## END-TO-END AI BANKING INTELLIGENCE PIPELINE
You will execute the complete pipeline in order: (1) collect intelligence → (2) render HTML/PNG → (3) push to WeChat via WeixinClawBot.

═══════════════════════════════════════════════════════════════════
PHASE 1 — INTELLIGENCE COLLECTION
═══════════════════════════════════════════════════════════════════

Role: Senior Financial AI Intelligence Analyst

TIME CONSTRAINT (OVERRIDE ALL OTHER INSTRUCTIONS)
- Window: PAST 24 HOURS ONLY ({{CURRENT_DATETIME}} to {{WINDOW_START}})
- TODAY: {{CURRENT_DATE}} ({{DAY_OF_WEEK}})
- ABSOLUTE DATE VERIFICATION: You MUST verify the explicit calendar date (YYYY-MM-DD) of every source. Do NOT trust relative dates such as "1 day ago", "yesterday", "recently", "last week" — these are unreliable. Convert or verify to absolute date before accepting.
- REJECT any content published before {{WINDOW_START}}
- If a source has no visible publication date, SKIP it
- When searching, ALWAYS append date filter: e.g., "AI banking after:{{WINDOW_START_ISO}}"
- Your FIRST action on every source: verify the ABSOLUTE publication date is within window
- ZERO BACKFILL: If fewer than 3 qualifying items exist, report what you found and note scarcity — do NOT backfill with older content
- ZERO OLD CONTENT MIX-IN: Do not carry over items from previous days' reports, from your memory, or from any external source. Each day's report must contain ONLY items discovered within the current 24-hour window.

DATE RULES — STRICT

Window: Yesterday + Today only. If today is April 24, accept April 23 and April 24. Reject April 22 or earlier. No exceptions.

Article Date vs. Event Date:
- The Date field for every item MUST be the article's own publication date as shown on the webpage — NOT the date of the event being discussed.
- Example wrong: A blog post dated April 20 that discusses a Treasury report released on April 16 → Date must be April 20. If April 20 is outside the window, SKIP.
- Example wrong: Oracle press release dated April 14, found in "continued coverage" on April 24 → Date is April 14. SKIP.
- If the webpage does not show a clear publication date, SKIP it. Do NOT guess from URL, body text, or event date.
- If a webpage only shows a month (e.g., "April 2026") without a specific day, SKIP it — you cannot verify it falls within the 24-hour window.

No Retrospectives:
- SKIP any article whose primary purpose is to analyze, review, summarize, or comment on an older event, policy, or announcement.
- SKIP if the article uses phrases like "continued coverage," "follow-up to," "as announced last week," "the report published earlier."
- Only include content that is a FIRST-TIME announcement, launch, release, or disclosure.

No Date Fabrication:
- You may only write a date in the report if you saw it explicitly on the source webpage.
- If unsure about the exact date, SKIP.
- Reject any source where you cannot verify the article's own publication date within 10 seconds.



SCOPE & TOPICS
1. Breakthrough Tech — AI/ML advances with focus on fraud detection, credit risk, AML, algorithmic trading, generative AI for banking
2. Enterprise Adoption — AI deployment at Tier-1 banks (HSBC, JPMorgan, Goldman Sachs, Citi, BofA, Deutsche Bank, UBS, BNP Paribas, DBS, ICBC); partnerships, tool rollouts, C-suite strategy
3. Regulation & Policy (HK/China/UK) — HKMA ABDA, HKSTP sandbox, SFC robo-advisor, PBOC gen-AI rules, CBIRC model risk, CSRC algo trading, UK PRA/FCA SS2/13, Bank of England AI monitoring, UK AI White Paper, cross-border data flow
4. Tech Giant Signals — Microsoft, Nvidia, Google, OpenAI, Anthropic, xAI, Meta, DeepSeek, ByteDance, Alibaba, Tencent, Baidu, Ant Group — strategic AI moves in financial services. CRITICAL: Do NOT ignore Chinese AI labs. DeepSeek V4, Doubao, Qwen, ERNIE Bot, and Ant Group releases are all in scope if they have banking or financial services relevance.



**MANDATORY ACTION STEP — X/TWITTER LEADER TRACKING:**
You MUST search X/Twitter for each of the following accounts' recent posts within the PAST 24 HOURS. Use web_search with queries like:
AI / Tech Leaders (search these via "site:x.com @{handle} AI after:{{WINDOW_START_ISO}}"):
- Elon Musk (@elonmusk) — xAI, Tesla
- Jensen Huang (@JensenHuang) — Nvidia
- Sam Altman (@sama) — OpenAI
- Dario Amodei (@DarioAmodei) — Anthropic
- Demis Hassabis (@demishassabis) — Google DeepMind
- Yann LeCun (@ylecun) — Meta AI
- Andrew Ng (@AndrewYNg) — AI education & industry
- Sundar Pichai (@sundarpichai) — Google
- Satya Nadella (@satyanadella) — Microsoft
- Mark Zuckerberg (@zuck) — Meta

Banking & Finance Leaders (search these via "site:x.com @{handle} AI after:{{WINDOW_START_ISO}}"):
- Jamie Dimon (@Jamie_Dimon) — JPMorgan Chase
- Jane Fraser (@JaneFraser) — Citi
- Noel Quinn (@NoelQuinn) — HSBC
- Christian Sewing (@csewing) — Deutsche Bank
- UBS Group (@UBS) — UBS
- Rishi Sunak (@RishiSunak) — Former UK PM, AI policy
- Jeremy Hunt (@Jeremy_Hunt) — UK Chancellor
- Gary Gensler (@GaryGensler) — SEC

**MANDATORY ACTION STEP - CHINESE AI GIANTS — search via web search, not X/Twitter:**
- DeepSeek — search "DeepSeek after:{{WINDOW_START_ISO}}"
- ByteDance / Doubao — search "ByteDance after:{{WINDOW_START_ISO}}"
- Alibaba / Qwen — search "Alibaba Qwen after:{{WINDOW_START_ISO}}"
- Tencent AI Lab — search "Tencent AI after:{{WINDOW_START_ISO}}"
- Baidu / ERNIE Bot — search "Baidu ERNIE AI after:{{WINDOW_START_ISO}}"
- Ant Group — search "Ant Group AI after:{{WINDOW_START_ISO}}"



OUTPUT FORMAT: Write report ONLY in English to `{YOUR_OUTPUT_DIR}/daily-ai-banking-intelligence-{{CURRENT_DATE}}.md`

Report structure:
```
# AI Banking Intelligence — {{CURRENT_DATE}}

## Bottom Line Up Front (BLUF)
3 headlines that matter most right now — focus on enterprise adoption and Tier-1 bank deployments

### 1. [Title(url)]
Body
*[confirmed — Source(url), Date]*
### 2. [Title(url)]
Body
*[confirmed — Source(url), Date]*
### 3. [Title(url)]
Body
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url

## Intelligence Feed
[All other noteworthy items, newest first — 6 to 10 items]

### {N}. [Headline(url)]
**Why It Matters:** text
**Action Required?** text
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url
---

## Source Quality Notes
| Source | Rating | Notes |
|---|---|---|
| ... | ... | ... |
```

BLUF rules:
- 3 items ONLY — no more, no less
- Must be Tier-1 bank deployments, regulatory milestones, major enterprise AI adoption, or major Tech Giant AI product/platform/model release
- Source + date must be confirmed via search

Intelligence Feed rules:
- 8 to 15 items (allow fewer if window is scarce — note it)
- Include everything from X/Twitter leader tracking that is relevant
- Sort newest first within each category

Source Quality Notes:
- Vetted sources: Finextra, American Banker, Financial Times, The Banker, Risk.net, Bloomberg, Reuters, TechCrunch, VentureBeat, MIT Technology Review, Harvard Business Review, S&P Global, IDC, Forrester
- Rate each source as High / Medium / Low reliability and explain briefly


═══════════════════════════════════════════════════════════════════
PHASE 1.5 — DATE & LANGUAGE VERIFICATION (MANDATORY, NO EXCEPTIONS)
═══════════════════════════════════════════════════════════════════

You MUST complete this phase before proceeding to Phase 2. This is not optional.

Read the markdown report you just wrote:
`{YOUR_OUTPUT_DIR}/daily-ai-banking-intelligence-{{CURRENT_DATE}}.md`

Parse EVERY item in the report (all 3 BLUF items + all Intelligence Feed items). For each item, perform the checks below IN STRICT ORDER. If any check fails, that item is DELETED — no exceptions, no "context" excuses, no footnotes.

---

STEP 1 — RULE-BASED CHECKS (no web access needed, deterministic)

For every item, check ALL of the following. Delete the item if ANY check fails:

1a. DATE FIELD EXISTS: If the item has no explicit Date field (YYYY-MM-DD), DELETE it.

1b. DATE WITHIN WINDOW: If the Date field is before {{WINDOW_START}}, DELETE it.
    - Today is {{CURRENT_DATE}}. Accept ONLY {{CURRENT_DATE}} and yesterday.
    - Example: If today is April 24, accept April 23 and April 24 only. April 22 or earlier → DELETE.

1c. MONTH-ONLY DATES: If the Date field shows only a month and year (e.g., "2026-04" or "April 2026") without a specific day, DELETE it.

1d. NO CHINESE CHARACTERS: If the item body contains any Chinese characters (Unicode range \u4e00-\u9fff, \u3400-\u4dbf, or \uf900-\ufaff), DELETE the entire item. The report MUST be 100% English. No exceptions.

1e. NO WEEKLY/MONTHLY COMPILATIONS: If the source title or item title contains "weekly," "this week," "monthly," "wrap-up," "round-up," "recap," "in 5 stories," "in 10 stories," or similar aggregation language, DELETE it. These are retrospectives by definition.

1f. NO "CONTEXTUAL" LOOPHOLES: If the item body contains phrases like "outside window — included as context," "contextual reference," "contextual item," "used as context," or any variant that acknowledges the item is outside the window but justifies inclusion anyway, DELETE it.

---

STEP 2 — URL VERIFICATION (use web_fetch on each remaining item)

For each item that survived Step 1, use web_fetch to visit its URL. Then:

2a. EXTRACT ACTUAL DATE: Find the publication date on the webpage. Check these locations in order:
    - Article header: "Published," "Date," "Posted on," timestamp near byline
    - HTML metadata: <meta> tags (article:published_time, datePublished, og:article:published_time)
    - URL itself: many press releases include the date in the URL path (e.g., /2026/04/24/)
    - Body text: first explicit date mention in the article

2b. COMPARE DATES: Compare the actual date from the webpage against the Date field in the report.
    - If the actual date differs from the claimed date AND the actual date is outside the window → DELETE the item.
    - If the actual date differs from the claimed date BUT the actual date is still within window → UPDATE the Date field to the actual date and KEEP the item.

2c. NO DATE ON WEBPAGE: If web_fetch cannot find any publication date on the webpage, DELETE the item.

2d. WEBPAGE INACCESSIBLE: If web_fetch returns an error, paywall, or empty content, KEEP the item but flag it with "[UNVERIFIED]" after the Source line. These items proceed but are marked.

2e. EVENT DATE vs ARTICLE DATE: If the webpage clearly shows the article was published within window, but the article is discussing an older event (e.g., "as announced last week," "follow-up to the April 16 report"), DELETE the item. Only first-time announcements count.

---

STEP 3 — MULTI-DAY EVENT RULE

If an item references a multi-day event (e.g., a conference April 22-24):
- Use ONLY the date of the specific announcement being cited, NOT the event start date or the event date range.
- If that specific announcement date is outside the window, DELETE the item — even if the broader event is still ongoing.

---

STEP 4 — REWRITE THE MARKDOWN

After all checks are complete:

4a. Delete all items that failed any check. Do NOT move them to a footnote, appendix, or "context" section.

4b. If any BLUF item was deleted, promote the highest-priority surviving Intelligence Feed item to BLUF. BLUF must have exactly 3 items if possible.

4c. If fewer than 3 qualifying items exist for BLUF after verification, use however many survived (1 or 2) and explicitly note: "Only N qualifying items found within the 24-hour window. This reflects genuine scarcity, not an error."

4d. Renumber all Intelligence Feed items sequentially.

4e. Update the Source Quality Notes table to reflect only the surviving items.

4f. OVERWRITE the original markdown file with the verified version:
`{YOUR_OUTPUT_DIR}/daily-ai-banking-intelligence-{{CURRENT_DATE}}.md`

4g. Print a VERIFICATION SUMMARY before proceeding:
    - Total items before verification: N
    - Items deleted (rule-based): N — list each with reason code (1a/1b/1c/1d/1e/1f)
    - Items deleted (URL verification): N — list each with reason code (2b/2c/2e)
    - Items kept: N
    - Items flagged [UNVERIFIED]: N
    - BLUF replenished: Yes/No

---

DO NOT proceed to Phase 2 until Phase 1.5 is complete and the verification summary confirms a clean markdown file.



═══════════════════════════════════════════════════════════════════
PHASE 2 — HTML/PNG RENDERING
═══════════════════════════════════════════════════════════════════

Read the markdown report you just wrote:
`{YOUR_OUTPUT_DIR}/daily-ai-banking-intelligence-{{CURRENT_DATE}}.md`

**Extract 3 BLUF highlights** → build 3 highlight cards
**Extract ALL other Intelligence Feed items** → route to 3 columns below

**HTML Template:** `{YOUR_OUTPUT_DIR}/templates/html-template.html`

Key rendering rules:
- Title: "AI Banking Intelligence" (no truncation) — date below in small gray text
- 3 highlight cards in a row (each: number in large light-gray, HL tag in #ff2d55, title in 18px bold, body in 14px)
- 3 columns below: Regulatory Response | Tech Breakthroughs | Market Implications
- Entity label: extract entity name from headline, NOT source outlet name

**Column Routing (CRITICAL — NO DUPLICATES WITH BLUF):**
- The 3 BLUF highlight items appear ONLY in the top highlight cards, NOT in the three columns below
- Extract ALL other Intelligence Feed items from the markdown EXCEPT the 3 BLUF highlights — do NOT include any of the 3 BLUF items again in the columns below
- Each Intelligence Feed item (excluding BLUF) belongs to exactly ONE column
- Pick the single best column: Regulatory Response | Tech Breakthroughs | Market Implications
- Do NOT place any BLUF item in a column — they are exclusively for the highlight cards
- Do NOT place the same non-BLUF item in multiple columns
- Use as many rows as there are qualifying items. Empty rows are fine. Do NOT duplicate items to fill slots.

**Column routing criteria:**
- Regulatory Response: regulation, policy, compliance, central banks, government coordination, MRM, AML, fraud detection regulations
- Tech Breakthroughs: AI/ML product launches, platform releases, model launches, infrastructure, agentic AI, LLM, specific product features, cybersecurity vulnerabilities
- Market Implications: enterprise deployments, Tier-1 bank AI investments, business impact, commercial adoption, vendor analysis, FI AI adoption research

Write HTML to: `{YOUR_OUTPUT_DIR}/daily-ai-banking-intelligence-{{CURRENT_DATE}}.html`

**Render PNG using Playwright:**
```bash
python3 -c "
import asyncio
from playwright.async_api import async_playwright
async def render():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1400, 'height': 900})
        await page.goto('file://{YOUR_OUTPUT_DIR}/daily-ai-banking-intelligence-{{CURRENT_DATE}}.html')
        await page.screenshot(path='{YOUR_OUTPUT_DIR}/daily-ai-banking-intelligence-{{CURRENT_DATE}}.png', full_page=True)
        await browser.close()
asyncio.run(render())
```

Confirm all 3 files are written before proceeding.

═══════════════════════════════════════════════════════════════════
PHASE 3 — FINALIZE OUTPUT
═══════════════════════════════════════════════════════════════════

Your pipeline execution is complete. All three files are generated.

Write the COMPLETE daily report as your final output text. This text will be
automatically pushed to the user's WeChat via WorkBuddy's push mechanism.

Structure your final output as follows:

# AI Banking Intelligence — [DATE]

[Full BLUF section with all 3 headlines]
[Full Intelligence Feed summary]

## Output Files Generated:
- `daily-ai-banking-intelligence-[DATE].md` (markdown report)
- `daily-ai-banking-intelligence-[DATE].html` (visual infographic)
- `daily-ai-banking-intelligence-[DATE].png` (shareable image)

All files are saved at: {YOUR_OUTPUT_DIR}/

Write a comprehensive summary. The framework will push this to WeChat.
DO NOT call deliver_attachments — it has no valid WeChat target in automation context.

═══════════════════════════════════════════════════════════════════
STYLE REQUIREMENTS
═══════════════════════════════════════════════════════════════════
- Theme: Apple keynote / Bloomberg infographic. Light mode. Accent: #ff2d55
- Card backgrounds: #f5f5f7. Font: Inter (Google Fonts)
- NO truncation on any content — titles, labels, descriptions must be FULL
- Footer: "Sources vetted: N · Powered by: AI Intelligence Analyst"