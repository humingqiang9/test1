#!/bin/bash

# Generate a random filename
output_file=$(mktemp)

# List all files in the current directory and save to the random file
ls -la > "$output_file"

echo "File list saved to: $output_file"