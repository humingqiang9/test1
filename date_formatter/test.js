const formatDateAndSave = require('./dateFormatter');

console.log('Testing date formatter function:');

// Test with current date
const file1 = formatDateAndSave();
console.log('Created file:', file1);

// Test with specific date
const specificDate = new Date(2023, 11, 25); // December 25, 2023
const file2 = formatDateAndSave(specificDate);
console.log('Created file:', file2);

// Test with another specific date
const anotherDate = new Date(2024, 0, 1); // January 1, 2024
const file3 = formatDateAndSave(anotherDate);
console.log('Created file:', file3);