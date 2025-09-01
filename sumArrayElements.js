// Function to calculate the sum of elements in an array
function sumArrayElements(arr) {
    // Check if input is an array
    if (!Array.isArray(arr)) {
        throw new Error('Input must be an array');
    }
    
    // Use reduce to sum all elements
    return arr.reduce((sum, current) => sum + current, 0);
}

// Example usage:
// const numbers = [1, 2, 3, 4, 5];
// console.log(sumArrayElements(numbers)); // Output: 15

// Export the function for use in other modules
module.exports = sumArrayElements;