const isValidEmail = require('./emailValidator');

// Test cases
const testEmails = [
  "user@example.com",      // Valid
  "test.email@domain.org", // Valid
  "invalid.email",         // Invalid
  "@domain.com",           // Invalid
  "user@",                 // Invalid
  "user@domain",           // Invalid
  ""                       // Invalid
];

console.log("Email Validation Results:");
console.log("======================");

testEmails.forEach(email => {
  console.log(`${email}: ${isValidEmail(email) ? 'Valid' : 'Invalid'}`);
});