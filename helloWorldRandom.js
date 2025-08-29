const fs = require('fs');
const path = require('path');

// Generate a random filename
const randomName = Math.random().toString(36).substring(2, 15) + Math.random().toString(36).substring(2, 15);
const fileName = `${randomName}.txt`;

// Write 'Hello World' to the file
fs.writeFile(fileName, 'Hello World', (err) => {
  if (err) {
    console.error('Error writing file:', err);
  } else {
    console.log('Successfully wrote "Hello World" to ' + fileName);
  }
});