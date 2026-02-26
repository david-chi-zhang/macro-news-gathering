# Macroeconomic News Gathering System

This project contains an automated system for gathering macroeconomic news from specified sources and generating categorized reports.

## 📁 Project Structure

```
D:\NewsAnalyst\
├── Demand\                          # Your request documents
│   ├── Bangladesh News.md
│   ├── South Africa News.md
│   └── .agents\skills\news-gathering\  # The reusable skill
│       ├── SKILL.md                 # Skill documentation
│       ├── scripts\                 # Helper scripts
│       │   └── generate_report.py   # Report generator
│       └── assets\                  # Templates (optional)
│
└── reports\                         # Generated reports
    ├── Bangladesh_News_YYYYMMDD.md
    ├── Bangladesh_News_YYYYMMDD.html
    ├── South_Africa_News_YYYYMMDD.md
    └── South_Africa_News_YYYYMMDD.html
```

## 🚀 How to Gather News Next Friday

### Option 1: Ask Me (Kimi Code CLI)

Simply tell me:
> "Gather this week's macro news for Bangladesh and South Africa using the news-gathering skill"

I'll:
1. Read the skill documentation
2. Scrape the specified websites
3. Generate new reports for you

### Option 2: Manual Step-by-Step

If you prefer to do it yourself or customize:

#### Step 1: Fetch Website Content

**For Bangladesh:**
```bash
# Financial Express - Get article URLs
fetch: https://thefinancialexpress.com.bd/page/economy/bangladesh

# Bangladesh Bank - Check latest MPS
fetch: https://www.bb.org.bd/en/index.php/monetaryactivity/monetarypolicy

# IMF - Check for new Article IV or press releases
fetch: https://www.imf.org/en/countries/bgd
fetch: https://www.imf.org/en/News/Articles/...

# Latest MPS (check if new version exists)
# Pattern: https://www.bb.org.bd/monetaryactivity/mps/mps_{h1/h2}fy{YY}.pdf
# Example: https://www.bb.org.bd/monetaryactivity/mps/mps_h2fy26.pdf (for July-Dec 2026)
```

**For South Africa:**
```bash
# SARB MPC Statements
fetch: https://www.resbank.co.za/en/home/publications/statements/mpc-statements

# Latest MPC (check current year/month)
fetch: https://www.resbank.co.za/en/home/publications/publication-detail-pages/statements/monetary-policy-statements/2026/{month}

# IMF
fetch: https://www.imf.org/en/countries/zaf
```

#### Step 2: Extract Specific Article URLs

**From Financial Express:**
- Look for links matching: `/economy/bangladesh/{article-name}`
- Full URL: `https://thefinancialexpress.com.bd{economy/bangladesh/...}`

**From IMF:**
- Look for: `/en/News/Articles/YYYY/MM/DD/...`
- Or: `/en/Publications/CR/...`

**From SARB:**
- Look for MPC statement links by year/month

#### Step 3: Create Articles JSON

Structure your findings:
```json
{
  "Monetary and Banking": [
    {
      "title": "Article Title",
      "summary": "One-line summary",
      "link": "https://specific-article-url.com"
    }
  ],
  "Inflation": [...],
  "GDP Growth": [...]
}
```

#### Step 4: Generate Reports

Use the helper script:
```bash
cd D:\NewsAnalyst\reports

python D:\NewsAnalyst\Demand\.agents\skills\news-gathering\scripts\generate_report.py \
  --country "Bangladesh" \
  --input bangladesh_articles.json \
  --output "Bangladesh_News_$(Get-Date -Format 'yyyyMMdd')"
```

Or use the Python function directly.

## 📋 Website Sources & Patterns

### Bangladesh

| Source | URL | What to Look For |
|--------|-----|------------------|
| Financial Express | https://thefinancialexpress.com.bd/page/economy/bangladesh | Article links: `/economy/bangladesh/...` |
| Bangladesh Bank MPS | https://www.bb.org.bd/en/index.php/monetaryactivity/monetarypolicy | PDF links or MPS list |
| **Latest MPS (Direct)** | `https://www.bb.org.bd/monetaryactivity/mps/mps_h1fy26.pdf` | **Check for updates** |
| IMF Bangladesh | https://www.imf.org/en/countries/bgd | GDP/inflation projections |
| IMF Press | https://www.imf.org/en/News/Articles/... | Article IV consultations |

**MPS URL Pattern:**
- Jan-June: `mps_h1fy{YY}.pdf` (e.g., `mps_h1fy26.pdf`)
- July-Dec: `mps_h2fy{YY}.pdf` (e.g., `mps_h2fy26.pdf`)

### South Africa

| Source | URL | What to Look For |
|--------|-----|------------------|
| BusinessTech | https://businesstech.co.za/news/5-things/ | Often empty (bot protection) |
| SARB MPC Statements | https://www.resbank.co.za/en/home/publications/statements/mpc-statements | MPC statement links |
| **Latest MPC** | `https://www.resbank.co.za/.../monetary-policy-statements/YYYY/month` | **Check for updates** |
| IMF South Africa | https://www.imf.org/en/countries/zaf | GDP/inflation projections |

**MPC URL Pattern:**
- `https://www.resbank.co.za/en/home/publications/publication-detail-pages/statements/monetary-policy-statements/{YYYY}/{month}`
- Example: `/2026/january`, `/2026/march`

## 📊 Categories to Use

When categorizing articles, use these standard categories:

1. **GDP Growth** - GDP data, economic growth forecasts
2. **Real Economic Development** - Industrial production, manufacturing, consumption, retail sales, employment
3. **Inflation** - CPI inflation, PPI inflation, price indices
4. **Monetary and Banking** - Policy rates, interest rates, banking regulations, interbank markets
5. **Public Finance** - Fiscal policies, budgets, government debt, infrastructure, treasury bonds
6. **International Trade** - Exports, imports, trade negotiations
7. **Foreign Exchange and Balance of Payments** - Exchange rates, forex reserves, forex policies, current/financial accounts
8. **Reform** - Major policy changes, sustainable development (South Africa)
9. **Others** - Uncategorized articles

## ⚠️ Known Issues & Workarounds

| Website | Issue | Workaround |
|---------|-------|------------|
| bb.org.bd MPC page | Bot protection | Use direct PDF URLs if known |
| businesstech.co.za | Often returns empty | Rely on SARB MPC statements instead |
| IMF pages | May block scraping | Use specific press release URLs |

## 📝 Report Format

Reports include:
- **Title** - Article headline
- **Summary** - One-line description
- **Link** - Direct URL to article/document
- **Category** - Macroeconomic category

Output files:
- `.md` - Markdown format for easy reading/editing
- `.html` - Styled format for sharing/viewing

## 🔄 Weekly Workflow (for Next Friday)

1. **Check existing reports** in `D:\NewsAnalyst\reports\`
2. **Fetch latest content** from all source websites
3. **Identify new articles** from past 7 days only
4. **Extract specific URLs** (not just base pages)
5. **Categorize** each article
6. **Generate reports** with current date
7. **Review and save** to `reports/` folder

## 🆘 Quick Command Reference

```bash
# Check current reports
ls D:\NewsAnalyst\reports\

# Fetch a webpage (PowerShell)
$html = (Invoke-WebRequest -Uri "URL" -UseBasicParsing).Content

# Extract links (PowerShell)
$matches = [regex]::Matches($html, 'href="(/economy/bangladesh/[^"]+)"')
$matches | ForEach-Object { $_.Groups[1].Value }

# Generate reports
cd D:\NewsAnalyst\reports
python ..\Demand\.agents\skills\news-gathering\scripts\generate_report.py ...
```

## 📞 Need Help?

If you encounter issues:
1. Check the skill documentation: `.agents/skills/news-gathering/SKILL.md`
2. Ask me to help troubleshoot specific websites
3. Try fetching problematic sites manually to verify access

---

**Last Updated:** 2026-02-26  
**Skill Version:** 1.0
