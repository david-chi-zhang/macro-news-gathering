#!/usr/bin/env python3
"""
News Gathering Report Generator
Generates macroeconomic news reports from scraped website data.
"""

import json
import sys
from datetime import datetime
from pathlib import Path


def generate_markdown_report(country, articles_by_category, output_path):
    """Generate Markdown report from categorized articles."""
    today = datetime.now().strftime("%Y-%m-%d")
    week_ago = datetime.now()
    week_ago_str = week_ago.strftime("%Y-%m-%d")
    
    md_content = f"""# Macroeconomic News Report - {country}

**Report Period:** Past 7 days  
**Generated:** {today}

---

"""
    
    total_articles = 0
    
    for category, articles in articles_by_category.items():
        if not articles:
            continue
            
        md_content += f"## {category}\n\n"
        md_content += "| Title | Summary | Link |\n"
        md_content += "|-------|---------|------|\n"
        
        for article in articles:
            title = article.get('title', 'N/A').replace('|', '\\|')
            summary = article.get('summary', 'N/A').replace('|', '\\|')
            link = article.get('link', 'N/A')
            md_content += f"| {title} | {summary} | [Link]({link}) |\n"
        
        md_content += "\n"
        total_articles += len(articles)
    
    md_content += f"---\n\n**Total Articles:** {total_articles}\n"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    return md_content


def generate_html_report(country, articles_by_category, output_path):
    """Generate HTML report from categorized articles."""
    today = datetime.now().strftime("%Y-%m-%d")
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Macroeconomic News Report - {country}</title>
    <style>
        * {{ box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            line-height: 1.6;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        .meta {{
            color: #7f8c8d;
            margin-bottom: 20px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 30px;
            padding: 10px;
            background: #ecf0f1;
            border-left: 4px solid #3498db;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            background: white;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }}
        th {{
            background: #3498db;
            color: white;
            padding: 12px;
            text-align: left;
            font-weight: 600;
        }}
        td {{
            padding: 12px;
            border-bottom: 1px solid #ecf0f1;
        }}
        tr:hover {{ background: #f8f9fa; }}
        a {{
            color: #3498db;
            text-decoration: none;
        }}
        a:hover {{ text-decoration: underline; }}
        .summary {{ max-width: 400px; }}
        .footer {{
            margin-top: 30px;
            padding-top: 20px;
            border-top: 2px solid #ecf0f1;
            color: #7f8c8d;
            font-weight: 600;
        }}
    </style>
</head>
<body>
    <h1>Macroeconomic News Report - {country}</h1>
    <div class="meta">
        <strong>Report Period:</strong> Past 7 days<br>
        <strong>Generated:</strong> {today}
    </div>
"""
    
    total_articles = 0
    
    for category, articles in articles_by_category.items():
        if not articles:
            continue
            
        html_content += f"    <h2>{category}</h2>\n"
        html_content += "    <table>\n"
        html_content += "        <tr><th>Title</th><th>Summary</th><th>Link</th></tr>\n"
        
        for article in articles:
            title = article.get('title', 'N/A').replace('<', '&lt;').replace('>', '&gt;')
            summary = article.get('summary', 'N/A').replace('<', '&lt;').replace('>', '&gt;')
            link = article.get('link', '#')
            html_content += f"        <tr>\n"
            html_content += f"            <td>{title}</td>\n"
            html_content += f"            <td class=\"summary\">{summary}</td>\n"
            html_content += f"            <td><a href=\"{link}\" target=\"_blank\">Link</a></td>\n"
            html_content += f"        </tr>\n"
        
        html_content += "    </table>\n"
        total_articles += len(articles)
    
    html_content += f"""
    <div class="footer">
        Total Articles: {total_articles}
    </div>
</body>
</html>"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return html_content


def main():
    """Main function to generate reports."""
    if len(sys.argv) < 4:
        print("Usage: python generate_report.py <country> <input_json> <output_prefix>")
        sys.exit(1)
    
    country = sys.argv[1]
    input_json = sys.argv[2]
    output_prefix = sys.argv[3]
    
    # Load articles data
    with open(input_json, 'r', encoding='utf-8') as f:
        articles_by_category = json.load(f)
    
    # Generate reports
    md_path = f"{output_prefix}.md"
    html_path = f"{output_prefix}.html"
    
    generate_markdown_report(country, articles_by_category, md_path)
    generate_html_report(country, articles_by_category, html_path)
    
    print(f"Reports generated:")
    print(f"  - {md_path}")
    print(f"  - {html_path}")


if __name__ == "__main__":
    main()
