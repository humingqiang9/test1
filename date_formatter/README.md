# Date Formatter

A simple JavaScript function that formats dates in DD/MM/AAAA format and saves them to files with random names.

## Function

```javascript
formatDateAndSave(date = new Date())
```

### Parameters
- `date` (Date, optional): The date to format. Defaults to the current date if not provided.

### Returns
- `string`: The name of the file where the date was saved.

## Usage

```javascript
const formatDateAndSave = require('./dateFormatter');

// Format and save current date
const fileName1 = formatDateAndSave();

// Format and save specific date
const fileName2 = formatDateAndSave(new Date(2023, 11, 25)); // December 25, 2023
```

## Example Output

When you run the function, it will create a file with a random name (e.g., `hd9w6pq7.txt`) containing the date formatted as:
```
02/09/2025
```

## Testing

Run the test script to see the function in action:
```bash
node test.js
```