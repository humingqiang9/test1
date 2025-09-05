#!/usr/bin/env python3
import random
import string

# Generate a random CSS filename
filename = "button-style-" + ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + ".css"
print(filename)