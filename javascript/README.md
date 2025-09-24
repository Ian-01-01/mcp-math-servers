# Math MCP Server

A Model Context Protocol (MCP) server that provides basic mathematical operations.

## Features

This MCP server provides two tools:

- **add**: Add two numbers together
- **subtract**: Subtract the second number from the first number

## Installation

1. Navigate to the project directory:
   ```bash
   cd math-mcp-server
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

## Usage

### Running the Server

```bash
npm start
```

The server runs on stdio and communicates using the MCP protocol.

### Ways to Call the MCP Tools

#### 1. Using the Test Client (Recommended for testing)

```bash
node test-client.js
```

This will demonstrate all available tools with sample calculations.

#### 2. Manual JSON-RPC Requests

Start the server and send JSON-RPC requests via stdin:

```bash
node index.js
```

Then type these requests (one per line):

**List available tools:**
```json
{"jsonrpc":"2.0","id":1,"method":"tools/list"}
```

**Call addition tool:**
```json
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"add","arguments":{"a":15,"b":25}}}
```

**Call subtraction tool:**
```json
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"subtract","arguments":{"a":100,"b":30}}}
```

#### 3. Programmatic Usage

Create your own client using the spawn pattern:

```javascript
import { spawn } from 'child_process';

const server = spawn('node', ['index.js'], { stdio: ['pipe', 'pipe', 'pipe'] });

// Send request
const request = {
  jsonrpc: '2.0',
  id: 1,
  method: 'tools/call',
  params: {
    name: 'add',
    arguments: { a: 10, b: 5 }
  }
};

server.stdin.write(JSON.stringify(request) + '\n');

// Handle response
server.stdout.on('data', (data) => {
  const response = JSON.parse(data.toString());
  console.log(response.result.content[0].text); // "10 + 5 = 15"
});
```

### Available Tools

#### add
Adds two numbers together.

**Parameters:**
- `a` (number): The first number to add
- `b` (number): The second number to add

**Example:**
```json
{
  "name": "add",
  "arguments": {
    "a": 5,
    "b": 3
  }
}
```
**Result:** "5 + 3 = 8"

#### subtract
Subtracts the second number from the first number.

**Parameters:**
- `a` (number): The number to subtract from
- `b` (number): The number to subtract

**Example:**
```json
{
  "name": "subtract",
  "arguments": {
    "a": 10,
    "b": 4
  }
}
```
**Result:** "10 - 4 = 6"

## Configuration

To use this MCP server with Claude Desktop, add the following to your MCP configuration:

```json
{
  "mcpServers": {
    "math": {
      "command": "node",
      "args": ["/path/to/math-mcp-server/index.js"]
    }
  }
}
```

## Development

Run with debugging enabled:
```bash
npm run dev
```

## Error Handling

The server includes comprehensive error handling:
- Invalid tool names return appropriate error messages
- Non-numeric inputs are validated and rejected
- Server errors are logged to stderr

## License

MIT
