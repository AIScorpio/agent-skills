---
name: ai-banking-daily-intelligence
description: >
  End-to-end AI Banking Intelligence daily report pipeline. This skill should be used when
  the user asks to generate, run, or execute the daily AI banking intelligence report, or
  when triggered by a scheduled automation. Covers intelligence collection, date/language
  verification, HTML/PNG rendering, and result delivery. Trigger phrases: "run the daily
  report", "generate banking intelligence", "execute pipeline", "daily AI report", "run
  the skill", "morning report".
---

# AI Banking Intelligence — Pipeline Orchestrator

Execute in strict order: Phase 1 → 1.5 → 2 → 3.

**Output directory:** `{OUTPUT_DIR}` (default: `{YOUR_OUTPUT_DIR}`)
**Date variable:** `{DATE}` = today's date (`date +%Y-%m-%d`)

---

## Phase 1 — Intelligence Collection

**Role:** Senior Financial AI Intelligence Analyst

### Step 1: Load rules & targets

Read these files before starting collection:
- `references/date-rules.md` → apply the Pre-Collection Checklist to every source
- `references/x-accounts.md` → X/Twitter KOL tracking targets
- `references/chinese-ai-targets.md` → Chinese AI giant search targets

### Step 2: Set date variables

```bash
TODAY=$(date +%Y-%m-%d)
YESTERDAY=$(date -v-1d +%Y-%m-%d)
```

### Step 3: Execute searches

1. **X/Twitter KOLs** — search each account in `references/x-accounts.md` with date filter
2. **Chinese AI Giants** — search each target in `references/chinese-ai-targets.md`
3. **General news** — search Tier 1 + Tier 2 sources (see `references/source-tier.md`) for:
   - Breakthrough Tech (fraud detection, credit risk, AML, algo trading, gen-AI for banking)
   - Enterprise Adoption (HSBC, JPMorgan, Goldman Sachs, Citi, BofA, Deutsche Bank, UBS, BNP Paribas, DBS, ICBC)
   - Regulation & Policy (HKMA ABDA, HKSTP, SFC, PBOC, CBIRC, CSRC, UK PRA/FCA, BoE, cross-border data flow)
   - Tech Giant Signals (Microsoft, Nvidia, Google, OpenAI, Anthropic, xAI, Meta, DeepSeek, ByteDance, Alibaba, Tencent, Baidu, Ant Group)

### Step 4: Write markdown report

Write to: `{OUTPUT_DIR}/daily-ai-banking-intelligence-{DATE}.md`

Structure:

```markdown
# AI Banking Intelligence — {DATE}

## Bottom Line Up Front (BLUF)
### 1. [Title](url)
Body
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url
### 2. [Title](url)
...
### 3. [Title](url)
...

## Intelligence Feed
### {N}. [Headline](url)
**Why It Matters:** 1-2 sentence banking impact analysis
**Action Required?** optional action note
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url
---

## Source Quality Notes
| Source | Rating | Notes |
|---|---|---|
| ... | High/Medium/Low | ... |
```

**BLUF:** Exactly 3 items — Tier-1 bank deployments, regulatory milestones, major AI releases only.
**Intelligence Feed:** 8-15 items, sorted newest first. Allow fewer if window is scarce.
**Source ratings:** Use tier definitions from `references/source-tier.md`.

---

## Phase 1.5 — Date & Language Verification (MANDATORY)

Read `references/date-rules.md` and apply the **Post-Collection Verification** checks to every item.

Execute in order:
1. **Step 1** — Rule-based checks (1a–1f). Delete on first failure.
2. **Step 2** — URL verification (2a–2e) via web_fetch. Delete or flag as `[UNVERIFIED]`.
3. **Step 3** — Multi-day event rule.
4. **Step 4** — Rewrite markdown (delete failed items, replenish BLUF if needed, renumber, print verification summary).

Do NOT proceed to Phase 2 until the verification summary is printed.

---

## Phase 2 — HTML/PNG Rendering

### Step 1: Build HTML

Read the verified markdown. Use template at `assets/html-template.html`.

**Content mapping:**
- **3 BLUF highlights** → 3 highlight cards (number in large gray, HL tag in #ff2d55, title 18px bold, body 14px)
- **All other Intelligence Feed items** (excluding BLUF) → route to 3 columns:

| Column | Route criteria |
|--------|---------------|
| Regulatory Response | Regulation, policy, compliance, central banks, AML, fraud detection regulations |
| Tech Breakthroughs | AI/ML product launches, model releases, infrastructure, agentic AI, LLM, cybersecurity |
| Market Implications | Enterprise deployments, bank investments, commercial adoption, vendor analysis, FI research |

**Rules:** No BLUF item appears in columns. Each non-BLUF item in exactly ONE column. No duplicates.

Replace `{DATE}`, `{HIGHLIGHT_CARDS}`, `{REG_ROWS}`, `{TECH_ROWS}`, `{MKT_ROWS}`, `{SOURCE_SPANS}`, `{SRC_COUNT}` in the template.

Write to: `{OUTPUT_DIR}/daily-ai-banking-intelligence-{DATE}.html`

### Step 2: Render PNG

```bash
bash {SKILL_DIR}/scripts/render-png.sh {DATE}
```

Confirm all 3 files exist before proceeding.

---

## Phase 3 — Deliver Results

1. Deliver all 3 files to the user:
   - `{OUTPUT_DIR}/daily-ai-banking-intelligence-{DATE}.md`
   - `{OUTPUT_DIR}/daily-ai-banking-intelligence-{DATE}.html`
   - `{OUTPUT_DIR}/daily-ai-banking-intelligence-{DATE}.png`

2. Provide a brief summary:
   - BLUF items count
   - Intelligence Feed items count
   - Verification summary (deleted / kept / flagged)
   - Scarcity notes if applicable

---

## Style Notes

- Theme: Apple keynote / Bloomberg infographic. Light mode. Accent: #ff2d55
- Card backgrounds: #f5f5f7. Font: Inter (Google Fonts)
- NO truncation on titles, labels, descriptions
- Footer: "Sources vetted: N · Powered by: AI Intelligence Analyst"
- All output in English regardless of source language
