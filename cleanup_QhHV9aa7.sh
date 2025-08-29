#!/bin/bash

# Script to delete files older than 30 days
# Usage: ./cleanup_*.sh [directory_path] [days]
# Default directory is current directory
# Default days is 30

# Set default values
DIRECTORY=${1:-.}
DAYS=${2:-30}

echo "Deleting files older than $DAYS days in directory: $DIRECTORY"

# Find and delete files older than specified days
find "$DIRECTORY" -type f -mtime +$DAYS -delete

# Check if find command was successful
if [ $? -eq 0 ]; then
    echo "Cleanup completed successfully."
else
    echo "Error occurred during cleanup."
    exit 1
fi