#!/bin/bash

# Generate a random filename using date and random number
random_name="file_list_$(date +%s)_$RANDOM.txt"

# List all files in the current directory and save to the random file
ls -la > "$random_name"

echo "File list saved to: $random_name"