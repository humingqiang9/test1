#!/usr/bin/env python3
"""
CSV to JSON Converter
This script converts a CSV file to JSON format.
"""

import csv
import json
import sys
import os
import argparse
import random
import string


def generate_random_filename(extension):
    """Generate a random filename with the given extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.{extension}"


def csv_to_json(csv_file_path, json_file_path):
    """Convert CSV file to JSON file."""
    try:
        # Read CSV file
        with open(csv_file_path, 'r', encoding='utf-8') as csv_file:
            # Use DictReader to convert each row to a dictionary
            csv_reader = csv.DictReader(csv_file)
            data = list(csv_reader)
        
        # Write JSON file
        with open(json_file_path, 'w', encoding='utf-8') as json_file:
            json.dump(data, json_file, indent=4)
        
        print(f"Successfully converted '{csv_file_path}' to '{json_file_path}'")
        return True
    
    except FileNotFoundError:
        print(f"Error: File '{csv_file_path}' not found.")
        return False
    except Exception as e:
        print(f"Error: {str(e)}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Convert CSV file to JSON format")
    parser.add_argument("csv_file", nargs='?', help="Path to the input CSV file")
    parser.add_argument("-o", "--output", help="Path to the output JSON file")
    
    args = parser.parse_args()
    
    # If no CSV file is provided, check if there's a default one or create sample data
    if not args.csv_file:
        # Check if there's a default CSV file
        if os.path.exists("sample.csv"):
            args.csv_file = "sample.csv"
        else:
            # Create a sample CSV file
            sample_data = [
                {"name": "John Doe", "age": "35", "city": "New York"},
                {"name": "Jane Smith", "age": "28", "city": "Los Angeles"},
                {"name": "Bob Johnson", "age": "42", "city": "Chicago"}
            ]
            
            with open("sample.csv", 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ["name", "age", "city"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(sample_data)
            
            print("Created a sample CSV file 'sample.csv'")
            args.csv_file = "sample.csv"
    
    # Determine output file name
    if args.output:
        json_file_path = args.output
    else:
        # Generate a random filename
        json_file_path = generate_random_filename("json")
    
    # Convert the CSV to JSON
    csv_to_json(args.csv_file, json_file_path)


if __name__ == "__main__":
    main()