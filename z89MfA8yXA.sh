#!/bin/bash

# Script to delete files older than 30 days
# Usage: ./script.sh [directory] [days]
# Default directory is current directory
# Default days is 30

DIRECTORY=${1:-.}
DAYS=${2:-30}

echo "Deleting files older than $DAYS days in $DIRECTORY"

# Find and delete files older than specified days
find "$DIRECTORY" -type f -mtime +$DAYS -delete

echo "Deletion complete"