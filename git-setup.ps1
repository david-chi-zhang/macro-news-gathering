# Git Setup Script for Macro News Gathering Project (PowerShell)
# Run this after installing Git

# Configure your GitHub username and email (uncomment and replace)
# git config --global user.name "Your Name"
# git config --global user.email "your.email@example.com"

# Navigate to project directory
Set-Location "D:\NewsAnalyst\Demand"

# Initialize git repository
git init

# Add all files
git add .

# First commit
git commit -m "Initial commit: macro news gathering skill

Features:
- Automated macroeconomic news gathering for Bangladesh and South Africa
- Reusable skill for AI agents (.agents/skills/news-gathering/)
- Report generation in Markdown and HTML formats
- Support for multiple sources: Financial Express, Bangladesh Bank, SARB, IMF"

# Rename branch to main
git branch -M main

Write-Host "==========================================" -ForegroundColor Green
Write-Host "Git repository initialized!" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Create a repository on GitHub named 'macro-news-gathering'"
Write-Host "2. Run the following command to add remote:"
Write-Host ""
Write-Host "   git remote add origin https://github.com/YOUR_USERNAME/macro-news-gathering.git" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. Then push:"
Write-Host ""
Write-Host "   git push -u origin main" -ForegroundColor Cyan
Write-Host ""
Write-Host "Replace YOUR_USERNAME with your actual GitHub username!" -ForegroundColor Red
