---
name: macro-news-gathering
description: Generate macroeconomic news gathering reports for specified countries by scraping designated websites, analyzing articles from the past 7 days, categorizing them, and outputting formatted reports in Markdown and HTML. Use when the user wants to collect macroeconomic news, create categorized news reports from central bank/IMF/financial news sources, or generate weekly news summaries for Bangladesh, South Africa, or similar economies.
---

# Macroeconomic News Gathering Skill

This skill automates the collection and categorization of macroeconomic news from specified sources.

## Quick Start

1. **Prepare demand file** (optional) - Create/update a `{Country} News.md` file with:
   - Target websites to scrape
   - Categories to use
   - Any specific requirements

2. **Run the news gathering script**:
   ```bash
   python .agents/skills/news-gathering/scripts/gather_news.py --country "Bangladesh" --output "reports/"
   ```

3. **Or manually** - Follow the workflow below.

## Workflow

### Step 1: Fetch Source Websites

For **Bangladesh**:
- https://thefinancialexpress.com.bd/page/economy/bangladesh
- https://www.bb.org.bd/en/index.php/monetaryactivity/mpc_resolution
- https://www.imf.org/en/countries/bgd
- https://www.bb.org.bd/en/index.php/monetaryactivity/monetarypolicy
- **Latest MPS PDF**: https://www.bb.org.bd/monetaryactivity/mps/mps_h1fy26.pdf (check for updates)

For **South Africa**:
- https://businesstech.co.za/news/5-things/
- https://www.resbank.co.za/en/home/newsroom
- https://www.imf.org/en/countries/zaf
- https://www.resbank.co.za/en/home/publications/statements/mpc-statements
- **Latest MPC Statement**: Look for current year at https://www.resbank.co.za/en/home/publications/publication-detail-pages/statements/monetary-policy-statements/YYYY/month

### Step 2: Extract Article Links

For **Financial Express Bangladesh**:
- Scrape page for article links matching pattern: `/economy/bangladesh/{article-slug}`
- Construct full URL: `https://thefinancialexpress.com.bd{economy/bangladesh/...}`

For **IMF**:
- Look for specific press releases: `/en/News/Articles/YYYY/MM/DD/...`
- Article IV consultation reports: `/en/Publications/CR/...`

For **Central Banks**:
- Check for PDF links (MPS, MPC resolutions)
- Direct PDF patterns: `/monetaryactivity/mps/mps_{period}.pdf`

### Step 3: Categorize Articles

Standard categories:
1. **GDP Growth** - GDP data, growth forecasts
2. **Real Economic Development** - Industrial/manufacturing production, consumption, retail, employment
3. **Inflation** - CPI, PPI, price indices
4. **Monetary and Banking** - Policy rates, banking regulations, interbank markets
5. **Public Finance** - Fiscal policy, budgets, government debt, infrastructure
6. **International Trade** - Exports, imports, trade negotiations
7. **Foreign Exchange and Balance of Payments** - Exchange rates, reserves, current account
8. **Reform** - Major policy changes (South Africa specific)
9. **Others** - Uncategorized

### Step 4: Generate Reports

Use the report generator:
```bash
python .agents/skills/news-gathering/scripts/generate_report.py \
  --country "Country Name" \
  --input articles.json \
  --output "Country_News_YYYYMMDD"
```

Or call `generate_html_report()` and `generate_markdown_report()` from Python.

## Key Patterns

### Bangladesh Bank MPS URL Pattern
- January-June: `https://www.bb.org.bd/monetaryactivity/mps/mps_h1fy{YY}.pdf`
- July-December: `https://www.bb.org.bd/monetaryactivity/mps/mps_h2fy{YY}.pdf`
- Example: `mps_h1fy26.pdf` = Jan-June 2026

### SARB MPC Statement URL Pattern
- `https://www.resbank.co.za/en/home/publications/publication-detail-pages/statements/monetary-policy-statements/{YYYY}/{month}`
- Example: `/2026/january`

### IMF Article IV Pattern
- Press releases: `https://www.imf.org/en/News/Articles/YYYY/MM/DD/pr-{number}-{country}-...`
- Country page: `https://www.imf.org/en/countries/{code}`

## Report Output

Reports are saved as:
- `{Country}_News_YYYYMMDD.md` - Markdown format
- `{Country}_News_YYYYMMDD.html` - Styled HTML format

Place in: `D:\NewsAnalyst\reports\`

## Troubleshooting

**Bot Protection**: Some sites (bb.org.bd MPC page) have anti-bot protection. 
- Try direct PDF URLs if known
- Note in report that page needs manual checking

**No Content**: If businesstech.co.za returns empty:
- May require JavaScript/browser rendering
- Use alternative: SARB newsroom + MPC statements

**Date Filtering**: Always filter articles to past 7 days only.
