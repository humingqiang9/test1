/**
 * Validates if a string is a valid email address
 * @param {string} email - The email address to validate
 * @returns {boolean} - True if the email is valid, false otherwise
 */
function isValidEmail(email) {
  // Basic check for empty or non-string inputs
  if (!email || typeof email !== 'string') {
    return false;
  }

  // Regular expression for basic email validation
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  
  // Test the email against the regex
  return emailRegex.test(email);
}

// Example usage:
// console.log(isValidEmail("user@example.com")); // true
// console.log(isValidEmail("invalid.email"));    // false