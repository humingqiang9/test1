#!/bin/bash

# Generate a random filename
random_name=$(openssl rand -hex 8).txt

# List all files in the current directory and save to the random file
ls -la > "$random_name"

echo "File listing saved to $random_name"