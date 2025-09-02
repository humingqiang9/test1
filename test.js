const { formatDateToDDMMYYYY, generateRandomFilename, saveFormattedDate } = require('./dateFormatter.js');

// Test 1: Date formatting
console.log('=== Test 1: Date Formatting ===');
const testDates = [
    new Date(2023, 0, 1),    // January 1, 2023
    new Date(2023, 11, 31),  // December 31, 2023
    new Date(2023, 5, 5)     // June 5, 2023
];

testDates.forEach(date => {
    console.log(`${date.toDateString()} => ${formatDateToDDMMYYYY(date)}`);
});

// Test 2: Random filename generation
console.log('\n=== Test 2: Random Filename Generation ===');
for (let i = 0; i < 5; i++) {
    console.log(generateRandomFilename());
}