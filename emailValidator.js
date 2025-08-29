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

  // Regular expression for email validation
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  
  return emailRegex.test(email);
}

// Export the function for use in other modules
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { isValidEmail };
}