#!/bin/bash

# Script to archive a directory using tar with a random filename
# Usage: ./archive_script.sh [directory_to_archive]

# Check if directory argument is provided
if [ $# -eq 0 ]; then
  echo "Usage: $0 [directory_to_archive]"
  echo "Example: $0 /path/to/directory"
  exit 1
fi

# Directory to archive
DIR_TO_ARCHIVE="$1"

# Check if the directory exists
if [ ! -d "$DIR_TO_ARCHIVE" ]; then
  echo "Error: Directory '$DIR_TO_ARCHIVE' does not exist."
  exit 1
fi

# Generate a random filename for the archive
RANDOM_STRING=$(openssl rand -hex 8)
ARCHIVE_NAME="archive_${RANDOM_STRING}.tar.gz"

# Create the archive
echo "Archiving directory '$DIR_TO_ARCHIVE' into '$ARCHIVE_NAME'..."
tar -czf "$ARCHIVE_NAME" "$DIR_TO_ARCHIVE"

# Check if the archive was created successfully
if [ $? -eq 0 ]; then
  echo "Archive created successfully: $ARCHIVE_NAME"
  echo "Archive size: $(du -h "$ARCHIVE_NAME" | cut -f1)"
else
  echo "Error: Failed to create archive."
  exit 1
fi