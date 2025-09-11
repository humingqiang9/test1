#!/bin/bash

# Script to check disk usage and alert if over 80%
# Get disk usage percentage (using / partition as an example)
USAGE=$(df / | awk 'NR==2 {print $5}' | sed 's/%//')

# Check if usage is over 80%
if [ "$USAGE" -gt 80 ]; then
    echo "WARNING: Disk usage is at ${USAGE}% which exceeds the 80% threshold!"
    # Here you could add commands to send an email or other alert
    # For example: mail -s "Disk Usage Alert" admin@example.com <<< "Disk usage is ${USAGE}%"
else
    echo "Disk usage is at ${USAGE}%. All good."
fi
