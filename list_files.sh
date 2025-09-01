#!/bin/bash

# Generate a random filename
random_filename=$(mktemp list_files_XXXXXX.txt)

# List all files in the current directory and save to the random file
ls -la > "$random_filename"

echo "File list saved to: $random_filename"