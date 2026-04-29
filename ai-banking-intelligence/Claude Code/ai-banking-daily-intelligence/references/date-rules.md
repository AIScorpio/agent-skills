# Date Verification Rules

Shared by Phase 1 (Collection) and Phase 1.5 (Verification).

## Window Definition

- **Today**: obtained via `date +%Y-%m-%d`
- **Yesterday**: obtained via `date -v-1d +%Y-%m-%d`
- **Accepted window**: Yesterday + Today ONLY. Reject anything before yesterday.
- Search filter format: `after:YYYY-MM-DD` (use yesterday's date)

## Pre-Collection Checklist (Phase 1)

Before accepting any source into the report:

- ☐ **Date exists?** Source has an explicit YYYY-MM-DD publication date. No date → SKIP.
- ☐ **Date within window?** Only yesterday and today accepted. Anything older → SKIP.
- ☐ **Not month-only?** "April 2026" without a day → SKIP.
- ☐ **Not a retrospective?** Title contains "weekly", "monthly", "wrap-up", "round-up", "recap", "in 5 stories" → SKIP.
- ☐ **First-time announcement?** Skip articles analyzing older events ("as announced last week", "follow-up to", "continued coverage").
- ☐ **Article date, not event date?** Use the article's own publication date, not the date of the event being discussed.
- ☐ **No date fabrication?** Only write a date if you saw it explicitly on the source webpage. Unsure → SKIP.
- ☐ **No backfill?** Fewer than 3 qualifying items is acceptable. Never pad with older content.
- ☐ **No contextual loopholes?** "Outside window — included as context" is forbidden. Out-of-window items are excluded in ALL forms — footnotes, context boxes, background sections.

## Post-Collection Verification (Phase 1.5)

Apply to every item in the draft report. Delete on first failed check.

### Step 1 — Rule-Based (no web access)

| Code | Check | Action |
|------|-------|--------|
| 1a | Date field exists (YYYY-MM-DD)? | No → DELETE |
| 1b | Date within window (yesterday/today)? | No → DELETE |
| 1c | Date is day-specific, not month-only? | Month-only → DELETE |
| 1d | Body contains no Chinese characters? | Chinese found → DELETE item |
| 1e | Title is not a weekly/monthly compilation? | Compilation → DELETE |
| 1f | No "contextual loophole" phrasing? | Loophole → DELETE |

### Step 2 — URL Verification (web_fetch each remaining item)

| Code | Check | Action |
|------|-------|--------|
| 2a | Extract actual date from webpage (header, meta tags, URL path, body) | — |
| 2b | Actual date matches report date? | Mismatch + outside window → DELETE. Mismatch + inside window → UPDATE date |
| 2c | Webpage shows a publication date? | No date found → DELETE |
| 2d | Webpage is accessible? | Error/paywall → KEEP, flag `[UNVERIFIED]` |
| 2e | Article is first-time announcement? | Retrospective → DELETE |

### Step 3 — Multi-Day Events

- Conference/event spanning multiple days: use ONLY the date of the specific announcement cited.
- Announcement date outside window → DELETE, even if the event is ongoing.

### Step 4 — Rewrite

- Delete all failed items (no footnotes, no appendix)
- If BLUF item deleted → promote highest-priority Intelligence Feed item to BLUF
- BLUF targets 3 items; if < 3 survived, note scarcity explicitly
- Renumber Intelligence Feed items sequentially
- Update Source Quality Notes to match surviving items only
- Overwrite the markdown file
- Print verification summary: total before / deleted by rule code / kept / flagged / BLUF replenished
