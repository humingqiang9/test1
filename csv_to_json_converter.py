import csv
import json
import sys
import os

def csv_to_json(csv_file_path, json_file_path):
    """
    Convert a CSV file to JSON format.
    
    Args:
        csv_file_path (str): Path to the input CSV file
        json_file_path (str): Path to the output JSON file
    """
    # List to store the data
    data = []
    
    # Read the CSV file
    with open(csv_file_path, 'r', encoding='utf-8') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        for row in csv_reader:
            data.append(row)
    
    # Write to JSON file
    with open(json_file_path, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, indent=4, ensure_ascii=False)
    
    print(f"Successfully converted {csv_file_path} to {json_file_path}")

def main():
    # Check if the correct number of arguments are provided
    if len(sys.argv) != 3:
        print("Usage: python csv_to_json.py <input_csv_file> <output_json_file>")
        sys.exit(1)
    
    input_csv = sys.argv[1]
    output_json = sys.argv[2]
    
    # Check if input CSV file exists
    if not os.path.exists(input_csv):
        print(f"Error: Input file '{input_csv}' does not exist.")
        sys.exit(1)
    
    # Convert CSV to JSON
    csv_to_json(input_csv, output_json)

if __name__ == "__main__":
    main()