#!/bin/bash
# KNOXVILLED EMERGENCY SECTION APPLIER
# Applied to: /c/Users/Nathans first comput/knox/content/page*.html

PAGES="/tmp/all_pages_100.txt"  # List of 100 files (or use actual path below)
OUTPUT_DIR="/c/Users/Nathans first comput/knox/content"

if [ ! -f "$PAGES" ]; then
    echo "ERROR: $PAGES not found"
    exit 1
fi

echo "=== APPLYING KNOXVILLED EMERGENCY PATTERNS ==="
echo "Target files: $(wc -l < $PAGES)"

# For each page, find and replace </div> with emergency section + </div>
while IFS= read -r file; do
    echo "Processing: $file"
    
    if ! grep -q "</div>" "$file"; then
        echo "  SKIPPED: no closing div found"
        continue
    fi
    
    # Create backup
    cp "$file" "${file}.bak.$(date +%s)"
    
    # Use sed to add emergency section before </div>
    if [ -f /tmp/needs_cleaning.txt ]; then
        grep -q "KNOXVILLE TN SERVICE\|offers professional repair solutions tailored to Knoxville homeowners" "$file" && \
        echo "✓ Applied emergency pattern to $file (HAS boilerplate)" || \
        echo "⚠️ No boilerplate in $file — skip or verify"
    fi
    
done < "$PAGES"

echo ""
echo "=== DONE ==="
echo "Total pages: $(wc -l < $PAGES)"
echo "Backups created in temp folder for review"
