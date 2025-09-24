# MCP Math Servers 🧮

Two complete implementations of a Model Context Protocol (MCP) server providing mathematical operations (addition and subtraction) in both **JavaScript** and **Python**.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow.svg)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)

## 🚀 Quick Start

### Python Implementation (Recommended) 🐍
```bash
cd python
python3 calc.py add 25 17        # → 25.0 + 17.0 = 42.0
python3 calc.py subtract 100 30  # → 100.0 - 30.0 = 70.0
```

### JavaScript Implementation 🟨
```bash
cd javascript
npm install
node calc.js add 25 17           # → 25 + 17 = 42
node calc.js subtract 100 30     # → 100 - 30 = 70
```

## 📁 Project Structure

```
mcp-math-servers/
├── 📖 README.md                 # This file
├── 🙈 .gitignore               # Git ignore rules
├── 🐍 python/                  # Python implementation
│   ├── server.py               # MCP server (no dependencies!)
│   ├── calc.py                 # CLI calculator
│   ├── test_client.py          # Automated tests
│   └── README.md               # Python-specific docs
└── 🟨 javascript/              # JavaScript implementation
    ├── index.js                # MCP server (uses MCP SDK)
    ├── calc.js                 # CLI calculator
    ├── test-client.js          # Automated tests
    ├── package.json            # Dependencies
    └── README.md               # JavaScript-specific docs
```

## 🎯 Available Tools

Both implementations provide the same MCP tools:

### `add`
Adds two numbers together.
- **Parameters:** `a` (number), `b` (number)
- **Example:** `add(5, 3)` → `"5 + 3 = 8"`

### `subtract`
Subtracts the second number from the first.
- **Parameters:** `a` (number), `b` (number)  
- **Example:** `subtract(10, 4)` → `"10 - 4 = 6"`

## 🔧 Usage Methods

### 1. Command Line Interface (Fastest)
```bash
# Python
python3 python/calc.py add 15 27

# JavaScript  
node javascript/calc.js add 15 27
```

### 2. Automated Testing
```bash
# Python
python3 python/test_client.py

# JavaScript
node javascript/test-client.js
```

### 3. Direct MCP Integration
Both servers implement the full MCP protocol and can be integrated with Claude Desktop or other MCP clients.

## 🆚 Implementation Comparison

| Feature | Python 🐍 | JavaScript 🟨 |
|---------|------------|---------------|
| **Dependencies** | ✅ **None** (stdlib only) | ❌ Needs Node.js + MCP SDK |
| **Setup Time** | ✅ **Instant** | ❌ `npm install` required |
| **Readability** | ✅ **Very clean** | ✅ Modern ES6+ |
| **Learning Curve** | ✅ **Beginner friendly** | ❌ More complex |
| **Performance** | ✅ Fast | ✅ Slightly faster I/O |
| **JSON Handling** | ✅ Built-in | ✅ Native |
| **Error Messages** | ✅ **Very clear** | ✅ Good |

## 🛠️ Installation & Setup

### Python Version (Recommended)
```bash
cd python
# No installation needed! Uses Python standard library only
python3 calc.py add 5 3
```

### JavaScript Version
```bash
cd javascript
npm install                    # Install MCP SDK
node calc.js add 5 3
```

## 🧪 Testing

Both implementations include comprehensive test suites:

```bash
# Test Python version
cd python && python3 test_client.py

# Test JavaScript version  
cd javascript && node test-client.js
```

## 🔌 Integration with Claude Desktop

Add either server to your Claude Desktop MCP configuration:

### Python Server
```json
{
  "mcpServers": {
    "math-python": {
      "command": "python3",
      "args": ["/path/to/mcp-math-servers/python/server.py"]
    }
  }
}
```

### JavaScript Server
```json
{
  "mcpServers": {
    "math-js": {
      "command": "node", 
      "args": ["/path/to/mcp-math-servers/javascript/index.js"]
    }
  }
}
```

## 📚 Learning Resources

This repository is perfect for:
- **Learning MCP protocol** - See two different implementation approaches
- **Understanding JSON-RPC** - Clear examples of request/response handling
- **Comparing languages** - Same functionality in Python vs JavaScript
- **Building your own tools** - Use as a template for custom MCP servers

## 🤝 Contributing

Feel free to:
- Add more mathematical operations (multiply, divide, etc.)
- Implement in other languages (Go, Rust, etc.) 
- Improve error handling
- Add more comprehensive tests
- Enhance documentation

## 📄 License

MIT License - feel free to use this code for learning or building your own MCP servers!

## 🎉 Quick Examples

```bash
# Python examples
python3 python/calc.py add 123.45 67.89     # → 191.34
python3 python/calc.py subtract -10 5       # → -15.0

# JavaScript examples  
node javascript/calc.js add 123.45 67.89    # → 191.34
node javascript/calc.js subtract -10 5      # → -15

# Run all tests
python3 python/test_client.py               # Python tests
node javascript/test-client.js              # JavaScript tests
```

---

**Choose Python for simplicity, choose JavaScript for ecosystem compatibility. Both work perfectly!** 🚀
