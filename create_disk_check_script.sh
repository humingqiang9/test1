#!/bin/bash

# Generate a random filename
random_name=$(cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 10 | head -n 1)
script_name="disk_check_${random_name}.sh"

# Create the disk usage check script
cat > "$script_name" << 'EOF'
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
EOF

# Make the script executable
chmod +x "$script_name"

echo "Script created: $script_name"
echo "To run it, execute: ./$script_name"