const fibonacci = require('./fibonacci_generator.js');

// Get the number of terms from command line arguments
const n = process.argv[2] ? parseInt(process.argv[2]) : 10;

// Generate and display the Fibonacci sequence
fibonacci(n);