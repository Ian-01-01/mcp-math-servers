#!/usr/bin/env python3
"""
Command-line calculator using Python MCP Math Server
Usage: python calc.py add 5 3
       python calc.py subtract 10 4
"""

import argparse
import asyncio
import json
import subprocess
import sys
from typing import Dict, Any


class MCPCalculator:
    """Command-line calculator using MCP server"""
    
    def __init__(self):
        self.server_process = None
    
    async def calculate(self, operation: str, a: float, b: float) -> str:
        """Perform calculation using MCP server"""
        
        # Start the MCP server
        self.server_process = subprocess.Popen(
            [sys.executable, "server.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        try:
            # Prepare the JSON-RPC request
            request = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/call",
                "params": {
                    "name": operation,
                    "arguments": {
                        "a": a,
                        "b": b
                    }
                }
            }
            
            # Send request to server
            request_json = json.dumps(request) + "\n"
            stdout, stderr = self.server_process.communicate(request_json, timeout=5)
            
            # Parse response
            if stdout.strip():
                response = json.loads(stdout.strip())
                if "result" in response:
                    return response["result"]["content"][0]["text"]
                elif "error" in response:
                    return f"Error: {response['error']['message']}"
            
            return "No response from server"
            
        except subprocess.TimeoutExpired:
            self.server_process.kill()
            return "Server timeout"
        except json.JSONDecodeError:
            return "Invalid response from server"
        except Exception as e:
            return f"Error: {str(e)}"
        finally:
            if self.server_process:
                self.server_process.terminate()


def show_usage():
    """Show usage information"""
    print("🧮 Python MCP Math Calculator")
    print("=============================\n")
    print("Usage:")
    print("  python calc.py add <number1> <number2>")
    print("  python calc.py subtract <number1> <number2>")
    print("")
    print("Examples:")
    print("  python calc.py add 15 27        # Adds 15 + 27")
    print("  python calc.py subtract 100 30  # Subtracts 100 - 30")
    print("  python calc.py add 3.14 2.86    # Works with decimals")
    print("")


async def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="MCP Math Calculator")
    parser.add_argument("operation", choices=["add", "subtract"], 
                       help="Operation to perform")
    parser.add_argument("a", type=float, help="First number")
    parser.add_argument("b", type=float, help="Second number")
    
    # Handle help and usage
    if len(sys.argv) == 1:
        show_usage()
        return
    
    try:
        args = parser.parse_args()
    except SystemExit:
        show_usage()
        return
    
    # Perform calculation
    calculator = MCPCalculator()
    
    operation_symbol = "+" if args.operation == "add" else "-"
    print(f"🔄 Calculating: {args.a} {operation_symbol} {args.b}...")
    
    result = await calculator.calculate(args.operation, args.a, args.b)
    print(f"🎯 {result}")


if __name__ == "__main__":
    asyncio.run(main())
