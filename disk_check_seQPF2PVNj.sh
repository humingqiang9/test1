#!/bin/bash

# Set the threshold for disk usage alert
THRESHOLD=80

# Get the root filesystem disk usage as a percentage
USAGE=$(df -h / | awk 'NR==2 {print $5}' | sed 's/%//')

# Check if usage exceeds the threshold
if [ "$USAGE" -gt "$THRESHOLD" ]; then
    echo "WARNING: Disk usage is at ${USAGE}% which exceeds the threshold of ${THRESHOLD}%"
    echo "Please consider cleaning up some files."
else
    echo "Disk usage is at ${USAGE}%, which is below the threshold of ${THRESHOLD}%"
fi
