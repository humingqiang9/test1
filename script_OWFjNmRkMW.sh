#!/bin/bash

# Generate a random name for the script
RANDOM_NAME="script_$(date +%s%N | sha256sum | base64 | head -c 10)"

# Create 5 empty files
for i in {1..5}; do
    touch "file_$i.txt"
    echo "Created file_$i.txt"
done

# Save this script with the random name
cp "$0" "${RANDOM_NAME}.sh"
echo "Script saved as ${RANDOM_NAME}.sh"

# Make the new script executable
chmod +x "${RANDOM_NAME}.sh"
echo "Made ${RANDOM_NAME}.sh executable"