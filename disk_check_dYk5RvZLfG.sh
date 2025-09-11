#!/bin/bash

# Get disk usage percentage (using / partition as an example)
USAGE=$(df / | tail -1 | awk '{print $5}' | sed 's/%//')

# Set threshold
THRESHOLD=80

# Check if usage exceeds threshold
if [ "$USAGE" -gt "$THRESHOLD" ]; then
    echo "WARNING: Disk usage is at ${USAGE}% which exceeds the threshold of ${THRESHOLD}%"
    # You could add email notification or other alerting mechanisms here
    exit 1
else
    echo "Disk usage is at ${USAGE}%. All good!"
    exit 0
fi
