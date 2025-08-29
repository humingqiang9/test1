/**
 * Returns the sum of all elements in an array
 * @param {number[]} arr - Array of numbers
 * @returns {number} Sum of array elements
 */
function sumArrayElements(arr) {
    // Check if input is an array
    if (!Array.isArray(arr)) {
        throw new Error('Input must be an array');
    }
    
    // Calculate sum using reduce
    return arr.reduce((sum, current) => {
        // Check if each element is a number
        if (typeof current !== 'number') {
            throw new Error('All array elements must be numbers');
        }
        return sum + current;
    }, 0);
}

// Example usage:
// const numbers = [1, 2, 3, 4, 5];
// console.log(sumArrayElements(numbers)); // Output: 15

// Export for use in other modules (optional)
// module.exports = sumArrayElements;