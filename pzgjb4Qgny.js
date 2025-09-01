// Demo file for sumArrayElements function
const sumArrayElements = require('./sumArrayElements');

// Test cases
const testArrays = [
    [1, 2, 3, 4, 5],
    [10, 20, 30],
    [-5, 0, 5],
    [1.5, 2.5, 3.5],
    []
];

console.log('Testing sumArrayElements function:');
testArrays.forEach((arr, index) => {
    try {
        const result = sumArrayElements(arr);
        console.log(`Test ${index + 1}: [${arr}] => ${result}`);
    } catch (error) {
        console.log(`Test ${index + 1}: Error - ${error.message}`);
    }
});