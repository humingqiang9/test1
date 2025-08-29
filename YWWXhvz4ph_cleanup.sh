#!/bin/bash

# Script to delete files older than specified days
# Default is 30 days

# Configuration
DAYS=${1:-30}  # Use first argument or default to 30
DIRECTORY=${2:-$(pwd)}  # Use second argument or current directory
LOGFILE="/tmp/file_cleanup_$(date +%Y%m%d_%H%M%S).log"

# Function to log messages
log_message() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOGFILE"
}

# Check if directory exists
if [ ! -d "$DIRECTORY" ]; then
    log_message "ERROR: Directory '$DIRECTORY' does not exist."
    exit 1
fi

log_message "Starting cleanup process..."
log_message "Directory: $DIRECTORY"
log_message "Days threshold: $DAYS"

# Find and delete files older than specified days
log_message "Searching for files older than $DAYS days..."

# First, let's list what would be deleted (dry run)
log_message "=== DRY RUN - Files that would be deleted ==="
find "$DIRECTORY" -type f -mtime +$DAYS -print | while read -r file; do
    log_message "Would delete: $file ($(stat -c %y "$file"))"
done

# Uncomment the following lines to actually delete the files
# log_message "=== ACTUAL DELETION ==="
# find "$DIRECTORY" -type f -mtime +$DAYS -delete -print | while read -r file; do
#     log_message "Deleted: $file"
# done

log_message "Cleanup process completed. Log saved to: $LOGFILE"