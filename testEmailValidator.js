// Test file for email validation functions

// Import the validation functions
const { isValidEmail, isValidEmailAdvanced } = require('./emailValidator.js');

// Test cases
const testEmails = [
  'user@example.com',       // Valid
  'test.email@domain.co.uk', // Valid
  'invalid.email',          // Invalid
  '@domain.com',            // Invalid
  'user@',                  // Invalid
  'user@domain',            // Invalid
  'valid_email123@test.org' // Valid
];

console.log('Testing basic email validation:');
testEmails.forEach(email => {
  console.log(`${email}: ${isValidEmail(email)}`);
});

console.log('\nTesting advanced email validation:');
testEmails.forEach(email => {
  console.log(`${email}: ${isValidEmailAdvanced(email)}`);
});