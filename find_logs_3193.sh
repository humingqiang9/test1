#!/bin/bash

# Script to find all .log files in the current directory
# Generated on: $(date)

echo "Searching for .log files in the current directory..."
echo "---------------------------------------------------"

# Find all .log files in the current directory (not recursive)
find . -maxdepth 1 -type f -name "*.log" | while read -r file; do
    echo "Found: $file"
done

echo "---------------------------------------------------"
echo "Search complete."