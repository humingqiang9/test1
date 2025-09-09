// Function to generate Fibonacci sequence up to n terms
function fibonacci(n) {
    const fibSequence = [];
    
    if (n <= 0) return fibSequence;
    
    // First two terms
    fibSequence[0] = 0;
    if (n === 1) return fibSequence;
    
    fibSequence[1] = 1;
    if (n === 2) return fibSequence;
    
    // Generate remaining terms
    for (let i = 2; i < n; i++) {
        fibSequence[i] = fibSequence[i - 1] + fibSequence[i - 2];
    }
    
    return fibSequence;
}

// Example usage
console.log("Fibonacci sequence (10 terms):");
console.log(fibonacci(10));

console.log("Fibonacci sequence (15 terms):");
console.log(fibonacci(15));