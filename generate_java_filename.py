#!/usr/bin/env python3
import random
import string
import sys

# Get file extension from command line argument
if len(sys.argv) > 1:
    extension = sys.argv[1]
else:
    extension = ".java"

# Generate a random filename
filename = "Main" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=5)) + extension
print(filename)