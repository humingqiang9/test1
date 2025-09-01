/**
 * Validates if a string is a valid email address
 * @param {string} email - The email address to validate
 * @returns {boolean} - True if the email is valid, false otherwise
 */
function isValidEmail(email) {
  // Check if email is a string and not empty
  if (typeof email !== 'string' || email.length === 0) {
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

// Export the function for use in other modules (Node.js)
// For browser usage, this function will be available globally
if (typeof module !== 'undefined' && module.exports) {
  module.exports = isValidEmail;
}