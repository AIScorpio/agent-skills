# Source Policy

## First Principles

The report is only as reliable as the publication dates and source evidence. Never fabricate dates, sources, URLs, verification status, or relevance. If a source cannot be verified quickly and explicitly, skip it unless the URL is inaccessible after the report item already passed all other checks; then mark it `[UNVERIFIED]`.

## Time Window

Use the computer's current timezone at runtime.

Accept only items whose source page shows an explicit publication date within the current window:

- `CURRENT_DATE`
- yesterday
- not before `WINDOW_START`

Reject content published before `WINDOW_START`. If the source page shows only relative time, no date, or month-only date, reject it.

The `Date` field in the report must be the article's own publication date as shown on the webpage, not the date of the event discussed.

## Absolute Date Rules

Delete the item if:

- no explicit `YYYY-MM-DD` date exists
- date is before the reporting window
- date is month-only, such as `2026-04` or `April 2026`
- date comes from the URL or body text but the page does not expose a publication date
- source requires guessing from an event date
- source is a retrospective, weekly/monthly compilation, roundup, recap, or follow-up

If the webpage date differs from the report date:

- update the report date if the webpage date is still within the window
- delete the item if the webpage date is outside the window

## Retrospectives And Backfill

Do not include older content for context. Do not backfill from memory, prior reports, or older sources.

Delete items with phrases such as:

- `continued coverage`
- `follow-up to`
- `as announced last week`
- `the report published earlier`
- `weekly`
- `this week`
- `monthly`
- `wrap-up`
- `round-up`
- `recap`
- `in 5 stories`
- `in 10 stories`
- `outside window`
- `included as context`
- `contextual reference`
- `used as context`

If fewer than 3 qualifying BLUF items exist, report scarcity rather than backfilling.

## Language Rule

The final report must be 100% English. Delete any item whose report body contains Chinese characters in these Unicode ranges:

- `\u4e00-\u9fff`
- `\u3400-\u4dbf`
- `\uf900-\ufaff`

Chinese companies, products, and names must be written in English transliteration or official English branding.

## URL Verification Procedure

For every item that survives deterministic checks:

1. Fetch the source URL.
2. Look for publication date in article header, byline area, metadata, URL path, then body text.
3. Prefer page-visible header/byline dates over metadata and URL path dates.
4. Compare the actual page date to the report date.
5. Delete items with no date, out-of-window dates, or retrospective framing.
6. Keep inaccessible/paywalled/empty pages only if the item otherwise passed checks, and mark `[UNVERIFIED]`.

## Verification Summary

Before rendering, print:

- Total items before verification
- Items deleted by deterministic rule, with reason codes
- Items deleted by URL verification, with reason codes
- Items kept
- Items flagged `[UNVERIFIED]`
- BLUF replenished: Yes/No

Reason codes:

- `1a`: missing explicit date field
- `1b`: date outside window
- `1c`: month-only date
- `1d`: Chinese characters present
- `1e`: weekly/monthly/recap/roundup retrospective
- `1f`: contextual loophole
- `2b`: webpage date differs and is outside window
- `2c`: no publication date on webpage
- `2e`: retrospective/follow-up event coverage
