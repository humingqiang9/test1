#!/bin/bash

# Script to check disk usage and alert if over 80%
# Get disk usage as a percentage (using / partition as an example)
USAGE=$(df / | grep -oE '[0-9]+%' | sed 's/%//')

# Check if usage is greater than 80
if [ "$USAGE" -gt 80 ]; then
    echo "WARNING: Disk usage is at ${USAGE}% which exceeds 80% threshold!"
    # You could add email notification or other alerting mechanisms here
    exit 1
else
    echo "Disk usage is at ${USAGE}%. All good."
    exit 0
fi