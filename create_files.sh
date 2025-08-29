#!/bin/bash

# Create a temporary directory for our files
temp_dir="temp_files_$(openssl rand -hex 4)"
mkdir -p "$temp_dir"
cd "$temp_dir"

# Generate a random name for the script
random_name=$(openssl rand -hex 8)

# Create 5 empty files
for i in {1..5}; do
    touch "file_$i.txt"
    echo "Created file_$i.txt"
done

# Save this script with the random name in the current directory
cp "../$(basename $0)" "${random_name}.sh"
echo "Script saved as ${random_name}.sh"

# Make the new script executable
chmod +x "${random_name}.sh"
echo "Made ${random_name}.sh executable"

echo "All files created in directory: $temp_dir"