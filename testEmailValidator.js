// Test file for emailValidator.js

// Import the function (Node.js style)
const { isValidEmail } = require('./emailValidator');

// Test cases
const testEmails = [
  'user@example.com',      // Valid
  'test.email@domain.org', // Valid
  'invalid.email',         // Invalid
  '@domain.com',           // Invalid
  'user@',                 // Invalid
  'user@domain',           // Invalid
  ''                       // Invalid
];

console.log('Email Validation Tests:');
console.log('====================');

testEmails.forEach(email => {
  const result = isValidEmail(email);
  console.log(`${email.padEnd(25)} => ${result ? 'Valid' : 'Invalid'}`);
});