#!/bin/bash
# Render HTML to PNG using Playwright
# Usage: bash render-png.sh YYYY-MM-DD

set -e

DATE="${1:?Usage: render-png.sh YYYY-MM-DD}"

BASE_DIR="${OUTPUT_DIR:?OUTPUT_DIR environment variable must be set}"
HTML_FILE="${BASE_DIR}/daily-ai-banking-intelligence-${DATE}.html"
PNG_FILE="${BASE_DIR}/daily-ai-banking-intelligence-${DATE}.png"

if [ ! -f "$HTML_FILE" ]; then
    echo "ERROR: HTML file not found: $HTML_FILE"
    exit 1
fi

python3 -c "
import asyncio
from playwright.async_api import async_playwright

async def render():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1400, 'height': 900})
        await page.goto('file://${HTML_FILE}')
        await page.screenshot(path='${PNG_FILE}', full_page=True)
        await browser.close()
        print(f'PNG saved: ${PNG_FILE}')

asyncio.run(render())
"

echo "Done: ${PNG_FILE}"
