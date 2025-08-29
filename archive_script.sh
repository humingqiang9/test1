#!/bin/bash

# Script to archive a directory with a random filename
# Author: Assistant

# Directory to archive (using the calculations directory)
DIR_TO_ARCHIVE="calculations"

# Generate a random filename using date and random characters
RANDOM_STRING=$(date +%s%N | sha256sum | base64 | head -c 10)
ARCHIVE_NAME="archive_${RANDOM_STRING}.tar.gz"

# Check if the directory exists
if [ ! -d "$DIR_TO_ARCHIVE" ]; then
    echo "Error: Directory '$DIR_TO_ARCHIVE' does not exist."
    exit 1
fi

# Create the archive using tar
echo "Archiving directory '$DIR_TO_ARCHIVE'..."
tar -czf "$ARCHIVE_NAME" "$DIR_TO_ARCHIVE"

# Check if the archive was created successfully
if [ $? -eq 0 ]; then
    echo "Successfully created archive: $ARCHIVE_NAME"
    echo "Archive size: $(du -h $ARCHIVE_NAME | cut -f1)"
else
    echo "Error: Failed to create archive."
    exit 1
fi