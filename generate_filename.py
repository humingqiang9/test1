#!/usr/bin/env python3
import random
import string

# Generate a random filename
filename = "App_" + ''.join(random.choices(string.ascii_lowercase, k=10)) + ".scala"
print(filename)