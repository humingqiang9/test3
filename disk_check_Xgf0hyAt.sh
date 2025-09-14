#!/bin/bash

# Script to check disk usage and alert if over 80%
# Author: Assistant

# Get the disk usage percentage (using / as the root filesystem)
USAGE=$(df / | awk 'NR==2 {print $5}' | sed 's/%//')

# Check if usage is greater than 80%
if [ "$USAGE" -gt 80 ]; then
    echo "WARNING: Disk usage is at ${USAGE}% which exceeds 80%!"
    # Optionally, you could add more actions here like sending an email
    # or logging to a file
else
    echo "Disk usage is at ${USAGE}%. All good."
fi
