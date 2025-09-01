#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import datetime

# Get current date and time
current_datetime = datetime.datetime.now()

# Format the date and time
formatted_datetime = current_datetime.strftime("%Y-%m-%d %H:%M:%S")

# Print the current date and time
print(f"Current date and time: {formatted_datetime}")
