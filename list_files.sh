#!/bin/bash

# Generate a random filename
random_file=$(mktemp)

# List all files in the current directory and save to the random file
ls -la > "$random_file"

echo "File list saved to: $random_file"