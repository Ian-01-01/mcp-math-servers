# Math MCP Server - Python Implementation

A Model Context Protocol (MCP) server implemented in Python that provides basic mathematical operations.

## Features

This Python MCP server provides two tools:

- **add**: Add two numbers together
- **subtract**: Subtract the second number from the first number

## Requirements

- Python 3.7 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Navigate to the project directory:
   ```bash
   cd math-mcp-server-python
   ```

2. No additional installation required - uses only Python standard library!

## Usage

### Ways to Use the Python MCP Server

#### 1. Command Line Calculator (Easiest) ⚡

```bash
# Addition
python calc.py add 25 17

# Subtraction  
python calc.py subtract 100 58

# With decimals
python calc.py add 3.14 2.86
```

#### 2. Test Client (Automated Testing) 🧪

```bash
python test_client.py
```

This runs automated tests demonstrating all tools.

#### 3. Manual JSON-RPC (Advanced) 🔧

```bash
# Start the server
python3 server.py

# Then send JSON-RPC requests:
{"jsonrpc":"2.0","id":1,"method":"tools/list"}
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"add","arguments":{"a":15,"b":25}}}
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"subtract","arguments":{"a":100,"b":30}}}
```

## Available Tools

### add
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
**Result:** "5.0 + 3.0 = 8.0"

### subtract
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
**Result:** "10.0 - 4.0 = 6.0"

## File Structure

```
math-mcp-server-python/
├── server.py          # Main MCP server implementation
├── calc.py            # Command-line calculator
├── test_client.py     # Automated test client
├── requirements.txt   # Dependencies (none needed!)
└── README.md          # This file
```

## Quick Examples

```bash
# Simple calculations
python calc.py add 123 456        # → 123.0 + 456.0 = 579.0
python calc.py add -10 5          # → -10.0 + 5.0 = -5.0  
python calc.py subtract 1000 999  # → 1000.0 - 999.0 = 1.0

# Run tests
python test_client.py             # → Runs all automated tests
```

## Integration with Claude Desktop

To use this Python MCP server with Claude Desktop, add this to your MCP configuration:

```json
{
  "mcpServers": {
    "math-python": {
      "command": "python",
      "args": ["/path/to/math-mcp-server-python/server.py"]
    }
  }
}
```

## Advantages of the Python Implementation

✅ **No dependencies** - Uses only Python standard library  
✅ **Simple and readable** - Easy to understand and modify  
✅ **Cross-platform** - Works on Windows, macOS, Linux  
✅ **Educational** - Great for learning MCP protocol  
✅ **Lightweight** - Minimal resource usage  

## Error Handling

The server includes comprehensive error handling:
- Invalid tool names return appropriate error messages
- Non-numeric inputs are validated and rejected
- JSON parsing errors are gracefully handled
- Server crashes are prevented with exception handling

## License

MIT
