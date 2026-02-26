#!/bin/bash
# Git Setup Script for Macro News Gathering Project
# Run this after installing Git

# Configure your GitHub username and email (replace with yours)
# git config --global user.name "Your Name"
# git config --global user.email "your.email@example.com"

# Navigate to project directory
cd "D:\NewsAnalyst\Demand"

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

# Add remote repository (REPLACE 'YOUR_USERNAME' with your actual GitHub username)
# Uncomment and modify the line below:
# git remote add origin https://github.com/YOUR_USERNAME/macro-news-gathering.git

echo "=========================================="
echo "Git repository initialized!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Update your GitHub username in this script"
echo "2. Uncomment the 'git remote add origin' line"
echo "3. Run: git push -u origin main"
echo ""
echo "Or manually run:"
echo "  git remote add origin https://github.com/YOUR_USERNAME/macro-news-gathering.git"
echo "  git push -u origin main"
