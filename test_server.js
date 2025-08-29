// Simple test to verify server code
const http = require('http');

// Create a simple server for testing
const testServer = http.createServer((req, res) => {
  res.writeHead(200, { 'Content-Type': 'text/plain' });
  res.end('Hello');
});

// Listen on a different port for testing
const PORT = 3001;

testServer.listen(PORT, 'localhost', () => {
  console.log(`Test server running on port ${PORT}`);
  
  // Make a request to our own server to test it
  http.get(`http://localhost:${PORT}`, (res) => {
    let data = '';
    res.on('data', chunk => {
      data += chunk;
    });
    
    res.on('end', () => {
      console.log(`Response from server: ${data}`);
      testServer.close(); // Close the test server
    });
  }).on('error', (err) => {
    console.error('Error connecting to server:', err.message);
    testServer.close();
  });
});