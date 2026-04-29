# Output Format

## Markdown Report

Write the verified markdown report in English:

```markdown
# AI Banking Intelligence - {CURRENT_DATE}

## Bottom Line Up Front (BLUF)
3 headlines that matter most right now, focused on enterprise adoption, Tier-1 bank deployments, regulatory milestones, or major AI platform releases.

### 1. [Title](url)
Body text.
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url

### 2. [Title](url)
Body text.
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url

### 3. [Title](url)
Body text.
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url

## Intelligence Feed

### 1. [Headline](url)
**Why It Matters:** text
**Action Required?** text
*Source:* Outlet | *Date:* YYYY-MM-DD | *URL:* url
---

## Source Quality Notes

| Source | Rating | Notes |
|---|---|---|
| Outlet | High/Medium/Low | Brief explanation. |
```

If fewer than 3 BLUF items qualify, write:

```text
Only N qualifying items found within the 24-hour window. This reflects genuine scarcity, not an error.
```

## BLUF Rules

- Use 3 items only when possible.
- Prioritize Tier-1 bank deployments, regulatory milestones, enterprise AI adoption, and major AI platform/model releases.
- Confirm source and date before including.
- If a BLUF item is deleted during verification, promote the highest-priority surviving Intelligence Feed item.

## Intelligence Feed Rules

- Target 8 to 15 items.
- Allow fewer when the window is scarce.
- Include relevant X/Twitter leader posts only when date and relevance are verified.
- Sort newest first where possible.
- Do not include BLUF duplicates.
- Write `Why It Matters` as the visual-summary source for the HTML renderer: concise, banking-relevant, and self-contained.
- If a feed item has an obvious visual label or route, optional fields may be added below the item and will be honored by the renderer:
- Use `Visual Column: Regulatory Response` only when the item's main subject is an official regulator, central bank, government/legal action, supervisory action, enforcement action, rulemaking, charter/licensing decision, or formal compliance milestone. Standards bodies, vendor risk tools, authentication mechanisms, fraud products, and bank/vendor deployments should normally be `Tech Breakthroughs` or `Market Implications`.

```markdown
**Visual Label:** OpenAI
**Visual Column:** Tech Breakthroughs
**Visual Summary:** Pricing bifurcation will push bank-grade workloads toward higher-cost Enterprise contracts with stronger data governance terms.
```

## Final Response

Return:

```markdown
# AI Banking Intelligence - {CURRENT_DATE}

[Full BLUF section]
[Full Intelligence Feed summary]

## Output Files Generated:
- `daily-ai-banking-intelligence-{CURRENT_DATE}.md` (markdown report)
- `daily-ai-banking-intelligence-{CURRENT_DATE}.html` (visual infographic)
- `daily-ai-banking-intelligence-{CURRENT_DATE}.png` (shareable image)

All files are saved at: {OUTPUT_DIR}
```

End by returning the final report text and generated file paths. Sending files through chat, messaging apps, or external transport systems is outside this skill.
