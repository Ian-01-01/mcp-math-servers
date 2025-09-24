#!/bin/bash

echo "🔧 Manual MCP Server Testing"
echo "=============================="
echo ""
echo "This shows how to manually send JSON-RPC requests to the MCP server"
echo ""

# Start the server and send requests manually
echo "Starting server and sending test requests..."
echo ""

# Create a temporary script to send requests
cat << 'EOF' > temp_requests.txt
{"jsonrpc":"2.0","id":1,"method":"tools/list"}
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"add","arguments":{"a":25,"b":17}}}
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"subtract","arguments":{"a":50,"b":8}}}
EOF

echo "📤 Sending requests to MCP server:"
echo "1. List tools"
echo "2. Add 25 + 17"
echo "3. Subtract 50 - 8"
echo ""

# Send the requests to the server
node index.js < temp_requests.txt 2>/dev/null &
SERVER_PID=$!

# Wait a moment for responses
sleep 2

# Clean up
kill $SERVER_PID 2>/dev/null
rm temp_requests.txt

echo ""
echo "✅ Manual testing complete!"
echo ""
echo "💡 Pro tip: You can also test interactively by running:"
echo "   node index.js"
echo "   Then type JSON-RPC requests manually and press Enter"
