const WebSocket = require('ws');

// Create a WebSocket server on port 8080
const wss = new WebSocket.Server({ port: 8080 });

wss.on('connection', (ws) => {
  console.log('New client connected!');

  // Send 'Hello' to the client upon connection
  ws.send('Hello');

  // Handle incoming messages from the client (optional for this example)
  ws.on('message', (message) => {
    console.log(`Received: ${message}`);
  });

  // Handle client disconnect
  ws.on('close', () => {
    console.log('Client disconnected');
  });
});

console.log('WebSocket server is running on ws://localhost:8080');