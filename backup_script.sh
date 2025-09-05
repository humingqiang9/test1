#!/bin/bash

# Check if a filename was provided as an argument
if [ $# -eq 0 ]; then
    echo "Usage: $0 <filename>"
    echo "Please provide the name of the file you want to back up."
    exit 1
fi

# Store the original filename
original_file="$1"

# Check if the file exists
if [ ! -f "$original_file" ]; then
    echo "Error: File '$original_file' not found."
    exit 1
fi

# Generate a random string for the backup filename
random_string=$(cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 8 | head -n 1)

# Create the backup filename with a timestamp and random string
backup_filename="${original_file}_backup_$(date +%Y%m%d_%H%M%S)_${random_string}"

# Create the backup by copying the original file
cp "$original_file" "$backup_filename"

# Check if the copy was successful
if [ $? -eq 0 ]; then
    echo "Backup created successfully: $backup_filename"
else
    echo "Error: Failed to create backup."
    exit 1
fi