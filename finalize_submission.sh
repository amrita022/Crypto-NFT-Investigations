#!/bin/bash

echo "================================"
echo "LAB 9 FINAL SUBMISSION CHECKLIST"
echo "================================"
echo ""

echo "📋 Checking required artifacts..."
echo ""

# Check addresses analyzed
echo "✓ Addresses analyzed:"
ls 03_analysis/*_transactions.csv 2>/dev/null | wc -l | xargs echo "  - Transaction CSVs:"
ls 03_analysis/*_token_transfers.csv 2>/dev/null | wc -l | xargs echo "  - Token CSVs:"

echo ""
echo "✓ Reports generated:"
ls 04_reporting/*.md 2>/dev/null || echo "  ⚠️  No reports found!"

echo ""
echo "⚠️  Manual tasks remaining:"
echo "  [ ] Take screenshots (minimum 12)"
echo "      - 3 for Exercise A (FTX Drainer)"
echo "      - 3 for Exercise A (Ronin Exploiter)"  
echo "      - 3 for Exercise B (Seed Transaction)"
echo "      - 3 for Exercise G (Comparison)"
echo ""
echo "  [ ] Archive pages on web.archive.org"
echo "  [ ] Document archive URLs in 01_intake/links.txt"
echo "  [ ] Generate final hash manifests"
echo "  [ ] Add 8-12 sentence explanations to each report"
echo ""

echo "📁 Directory structure:"
tree -L 2 -I 'venv|__pycache__|*.pyc' . 2>/dev/null || find . -maxdepth 2 -type d -not -path '*/\.*' -not -path '*/venv*'

echo ""
echo "================================"
echo "Next steps:"
echo "1. Take required screenshots"
echo "2. Run: python hash_utility.py 02_preservation/"
echo "3. Run: python hash_utility.py 03_analysis/"
echo "4. Edit reports to add detailed explanations"
echo "5. Create final ZIP for submission"
echo "================================"
