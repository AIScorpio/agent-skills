# Agent Skills

Ready-to-use skill definitions for AI coding agents — daily AI banking intelligence reports across **Claude Code**, **OpenAI Codex**, and **WorkBuddy**.

## What It Does

Each skill runs an end-to-end pipeline that:

1. **Collects** AI + banking intelligence from Tier-1 financial news, tech outlets, X/Twitter KOLs, and Chinese AI giants
2. **Verifies** every source against strict date-window and language rules
3. **Renders** a verified markdown report into a polished HTML infographic + PNG screenshot
4. **Delivers** all three outputs (`.md`, `.html`, `.png`) to your output directory

## Sample Output

<table>
  <tr>
    <td><img src="daily-ai-banking-intelligence-2026-04-25.png" width="420" /></td>
    <td><img src="daily-ai-banking-intelligence-2026-04-26.png" width="420" /></td>
  </tr>
  <tr>
    <td align="center"><sub>2026-04-25</sub></td>
    <td align="center"><sub>2026-04-26</sub></td>
  </tr>
  <tr>
    <td><img src="daily-ai-banking-intelligence-2026-04-28.png" width="420" /></td>
    <td><img src="daily-ai-banking-intelligence-2026-04-29.png" width="420" /></td>
  </tr>
  <tr>
    <td align="center"><sub>2026-04-28</sub></td>
    <td align="center"><sub>2026-04-29</sub></td>
  </tr>
</table>

## Repository Structure

```
agent-skills/
├── Claude Code/
│   └── ai-banking-daily-intelligence/    # Claude Code skill
│       ├── SKILL.md                      # Main pipeline orchestrator
│       ├── scripts/
│       │   └── render-png.sh             # HTML → PNG via Playwright
│       ├── references/
│       │   ├── date-rules.md             # Date verification rules
│       │   ├── source-tier.md            # Source reliability tiers
│       │   ├── x-accounts.md             # X/Twitter KOL tracking list
│       │   └── chinese-ai-targets.md     # Chinese AI giant search targets
│       └── assets/
│           └── html-template.html        # Infographic HTML template
│
├── Codex/
│   └── daily-ai-banking-intelligence/    # OpenAI Codex skill
│       ├── SKILL.md                      # Main pipeline orchestrator
│       ├── agents/
│       │   └── openai.yaml               # Codex agent interface config
│       ├── scripts/
│       │   ├── route_items.py            # Parse & route items to columns
│       │   ├── render_report.py          # Markdown → HTML + PNG renderer
│       │   └── verify_report.py          # Deterministic date/language checks
│       ├── references/
│       │   ├── output-format.md          # Markdown report structure
│       │   ├── renderer-prompt.md        # HTML rendering specification
│       │   ├── topic-scope.md            # Topic scope & watchlists
│       │   └── source-policy.md          # Source verification policy
│       └── assets/
│           └── html-template.html        # Infographic HTML template
│
└── WorkBuddy/
    └── automation-20260422231623/        # WorkBuddy automation skill
        ├── automation_main_prompt.md     # Full pipeline prompt
        ├── prompts/
        │   └── renderer-prompt.md       # HTML rendering specification
        └── templates/
            └── html-template.html        # Infographic HTML template
```

## Prerequisites

### Python Environment

PNG rendering requires **Playwright**:

```bash
pip install playwright
playwright install chromium
```

### Web Search Access

The skill needs web search capability (built into your agent platform). No extra API keys required beyond what your agent already provides.

## Setup

### Step 1: Choose your output directory

Pick a directory where reports will be saved. For example:

```
~/daily-banking-reports
```

### Step 2: Replace the `{YOUR_OUTPUT_DIR}` placeholder

Search and replace `{YOUR_OUTPUT_DIR}` across all files with your actual path. Files that need updating:

| File | What to replace |
|------|----------------|
| `Claude Code/ai-banking-daily-intelligence/SKILL.md` | Line 16: `{YOUR_OUTPUT_DIR}` → your path |
| `Codex/daily-ai-banking-intelligence/SKILL.md` | Line 22: `{YOUR_OUTPUT_DIR}` → your path |
| `Codex/daily-ai-banking-intelligence/references/renderer-prompt.md` | Line 15: `{YOUR_OUTPUT_DIR}` → your path |
| `WorkBuddy/automation-*/automation_main_prompt.md` | All `{YOUR_OUTPUT_DIR}/` occurrences → your path |
| `WorkBuddy/automation-*/prompts/renderer-prompt.md` | All `{YOUR_OUTPUT_DIR}/` occurrences → your path |

Quick one-liner (run from repo root):

```bash
find . -type f \( -name "*.md" -o -name "*.sh" \) \
  -exec sed -i '' 's|{YOUR_OUTPUT_DIR}|/your/actual/path|g' {} +
```

### Step 3: Set environment variable (Claude Code skill)

The `render-png.sh` script reads `OUTPUT_DIR`:

```bash
export OUTPUT_DIR=/your/actual/path
```

Add this to your shell profile (`~/.zshrc` or `~/.bashrc`) for persistence.

## Usage

### Claude Code

Copy the `Claude Code/ai-banking-daily-intelligence/` folder to your Claude Code skills directory:

```bash
cp -r "Claude Code/ai-banking-daily-intelligence" ~/.claude/skills/
```

Then trigger with phrases like:

- "run the daily report"
- "generate banking intelligence"
- "morning report"

### OpenAI Codex

Copy the `Codex/daily-ai-banking-intelligence/` folder to your Codex skills directory and trigger with:

- "Run the daily AI banking intelligence pipeline for today"

### WorkBuddy

Upload the `WorkBuddy/automation-*` folder as an automation prompt in WorkBuddy, then schedule it to run daily.

## Output

Each run produces three files in your output directory:

| File | Description |
|------|-------------|
| `daily-ai-banking-intelligence-YYYY-MM-DD.md` | Verified markdown report |
| `daily-ai-banking-intelligence-YYYY-MM-DD.html` | Visual infographic (light mode, Bloomberg-style) |
| `daily-ai-banking-intelligence-YYYY-MM-DD.png` | Shareable screenshot (1400px wide) |

## Report Contents

- **BLUF (Bottom Line Up Front):** 3 must-know headlines
- **Intelligence Feed:** 8–15 verified items routed into three columns:
  - Regulatory Response
  - Tech Breakthroughs
  - Market Implications
- **Source Quality Notes:** Reliability ratings for each source

## Topics Covered

- AI/ML for fraud detection, credit risk, AML, algorithmic trading
- Enterprise AI deployment at Tier-1 banks (HSBC, JPMorgan, Goldman Sachs, etc.)
- HK / China / UK AI regulation and financial policy
- Major AI model/platform releases with financial-services relevance
- Chinese AI giants (DeepSeek, ByteDance, Alibaba, Tencent, Baidu, Ant Group)

## Customization

- **Source lists:** Edit `references/x-accounts.md` and `references/chinese-ai-targets.md` (Claude Code) or `references/topic-scope.md` (Codex) to add/remove tracking targets
- **Date window:** Adjust `references/date-rules.md` (Claude Code) or `references/source-policy.md` (Codex) to change the accepted publication window
- **Visual theme:** Modify `assets/html-template.html` / `templates/html-template.html` to change colors, fonts, or layout

## License

MIT
