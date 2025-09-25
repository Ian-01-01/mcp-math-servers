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

### create_csv
Creates a CSV file with random data.

**Parameters:**
- `filename` (string): Name of the CSV file to create (e.g., 'data.csv')
- `rows` (number, optional): Number of rows to generate (default: 100)
- `columns` (array, optional): Column names for the CSV (default: ["id", "name", "age", "score", "category"])

**Example:**
```json
{
  "name": "create_csv",
  "arguments": {
    "filename": "sample.csv",
    "rows": 50,
    "columns": ["id", "name", "age", "score", "category"]
  }
}
```
**Result:** "✅ Created CSV file 'sample.csv' with 50 rows and 5 columns: id, name, age, score, category"

### read_csv
Reads and displays CSV file data.

**Parameters:**
- `filename` (string): Name of the CSV file to read
- `limit` (number, optional): Maximum number of rows to display (default: 10)

**Example:**
```json
{
  "name": "read_csv",
  "arguments": {
    "filename": "sample.csv",
    "limit": 5
  }
}
```
**Result:** Formatted table showing the first 5 rows of the CSV file

### csv_stats
Gets statistics about a CSV file.

**Parameters:**
- `filename` (string): Name of the CSV file to analyze

**Example:**
```json
{
  "name": "csv_stats",
  "arguments": {
    "filename": "sample.csv"
  }
}
```
**Result:** Statistics including row count, column count, and data analysis for numeric columns

## File Structure

```
math-mcp-server-python/
├── server.py          # Main MCP server implementation  
├── calc.py            # Command-line calculator
├── csv_tool.py        # Command-line CSV tool
├── test_client.py     # Automated test client
├── test_csv.py        # CSV functionality test client
├── requirements.txt   # Dependencies (none needed!)
├── *.csv              # Generated CSV files
└── README.md          # This file
```

## Quick Examples

```bash
# Simple calculations
python calc.py add 123 456        # → 123.0 + 456.0 = 579.0
python calc.py add -10 5          # → -10.0 + 5.0 = -5.0  
python calc.py subtract 1000 999  # → 1000.0 - 999.0 = 1.0

# CSV operations
python3 csv_tool.py create data.csv 100          # Create CSV with 100 rows
python3 csv_tool.py create employees.csv 50 id name department salary  # Custom columns
python3 csv_tool.py read data.csv 5              # Read first 5 rows
python3 csv_tool.py stats data.csv               # Get statistics

# Run tests
python test_client.py             # → Runs math operation tests
python test_csv.py               # → Runs CSV functionality tests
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
