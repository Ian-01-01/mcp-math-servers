#!/usr/bin/env python3
"""
Math MCP Server - Python Implementation
Provides tools for basic mathematical operations: addition and subtraction
"""

import asyncio
import json
import sys
from typing import Any, Dict, List, Union

# Simple JSON-RPC MCP server implementation
class MathMCPServer:
    """Math MCP Server implementation using JSON-RPC over stdio"""
    
    def __init__(self):
        self.tools = {
            "add": {
                "name": "add",
                "description": "Add two numbers together",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "a": {
                            "type": "number",
                            "description": "The first number to add"
                        },
                        "b": {
                            "type": "number", 
                            "description": "The second number to add"
                        }
                    },
                    "required": ["a", "b"]
                }
            },
            "subtract": {
                "name": "subtract",
                "description": "Subtract the second number from the first number",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "a": {
                            "type": "number",
                            "description": "The number to subtract from"
                        },
                        "b": {
                            "type": "number",
                            "description": "The number to subtract"
                        }
                    },
                    "required": ["a", "b"]
                }
            }
        }
    
    def handle_add(self, arguments: Dict[str, Any]) -> str:
        """Handle addition operation"""
        try:
            a = float(arguments.get("a", 0))
            b = float(arguments.get("b", 0))
            result = a + b
            return f"{a} + {b} = {result}"
        except (TypeError, ValueError):
            raise ValueError("Both arguments must be valid numbers")
    
    def handle_subtract(self, arguments: Dict[str, Any]) -> str:
        """Handle subtraction operation"""
        try:
            a = float(arguments.get("a", 0))
            b = float(arguments.get("b", 0))
            result = a - b
            return f"{a} - {b} = {result}"
        except (TypeError, ValueError):
            raise ValueError("Both arguments must be valid numbers")
    
    def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Handle incoming JSON-RPC request"""
        try:
            method = request.get("method")
            request_id = request.get("id")
            
            if method == "tools/list":
                return {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {
                        "tools": list(self.tools.values())
                    }
                }
            
            elif method == "tools/call":
                params = request.get("params", {})
                tool_name = params.get("name")
                arguments = params.get("arguments", {})
                
                if tool_name == "add":
                    result_text = self.handle_add(arguments)
                elif tool_name == "subtract":
                    result_text = self.handle_subtract(arguments)
                else:
                    raise ValueError(f"Unknown tool: {tool_name}")
                
                return {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": result_text
                            }
                        ]
                    }
                }
            
            else:
                raise ValueError(f"Unknown method: {method}")
                
        except Exception as e:
            return {
                "jsonrpc": "2.0",
                "id": request.get("id"),
                "error": {
                    "code": -1,
                    "message": str(e)
                }
            }
    
    async def run(self):
        """Run the server, reading from stdin and writing to stdout"""
        print("Math MCP Server (Python) running on stdio", file=sys.stderr)
        
        try:
            while True:
                line = await asyncio.get_event_loop().run_in_executor(
                    None, sys.stdin.readline
                )
                
                if not line:
                    break
                
                line = line.strip()
                if not line:
                    continue
                
                try:
                    request = json.loads(line)
                    response = self.handle_request(request)
                    print(json.dumps(response))
                    sys.stdout.flush()
                except json.JSONDecodeError:
                    # Ignore invalid JSON
                    continue
                    
        except KeyboardInterrupt:
            pass
        except Exception as e:
            print(f"Server error: {e}", file=sys.stderr)


async def main():
    """Main entry point"""
    server = MathMCPServer()
    await server.run()


if __name__ == "__main__":
    asyncio.run(main())
