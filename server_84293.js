const http = require('http');

const server = http.createServer((req, res) => {
  console.log('Request received');
  res.statusCode = 200;
  res.setHeader('Content-Type', 'text/plain');
  res.end('Hello');
});

const port = 3000;
server.listen(port, '0.0.0.0', () => {
  console.log(`Server running at http://0.0.0.0:${port}/`);
});

server.on('error', (error) => {
  console.error('Server error:', error);
});