import csv
import json
import random
import string

def generate_random_filename(extension):
    """Generate a random filename with the given extension."""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.{extension}"

def csv_to_json(csv_file_path):
    """Convert a CSV file to JSON format."""
    data = []
    
    # Read the CSV file
    with open(csv_file_path, 'r', encoding='utf-8') as csv_file:
        csv_reader = csv.DictReader(csv_file)
        for row in csv_reader:
            data.append(row)
    
    # Generate a random filename for the JSON output
    json_filename = generate_random_filename('json')
    
    # Write the data to a JSON file
    with open(json_filename, 'w', encoding='utf-8') as json_file:
        json.dump(data, json_file, indent=4)
    
    return json_filename

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) != 2:
        print("Usage: python csv_to_json.py <csv_file>")
        sys.exit(1)
    
    csv_file_path = sys.argv[1]
    
    try:
        output_file = csv_to_json(csv_file_path)
        print(f"CSV file successfully converted to JSON. Output file: {output_file}")
    except FileNotFoundError:
        print(f"Error: File '{csv_file_path}' not found.")
    except Exception as e:
        print(f"Error: {e}")