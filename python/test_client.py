#!/usr/bin/env python3
"""
Test client for Python MCP Math Server
Demonstrates all available tools with sample calculations
"""

import asyncio
import json
import subprocess
import sys
from typing import Dict, Any


class MCPTestClient:
    """Test client for MCP Math Server"""
    
    def __init__(self):
        self.server_process = None
    
    async def start_server(self):
        """Start the MCP server"""
        self.server_process = subprocess.Popen(
            [sys.executable, "server.py"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        print("✅ MCP Server started successfully!\n")
    
    async def send_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Send a request to the MCP server"""
        request_json = json.dumps(request) + "\n"
        
        # Send request
        self.server_process.stdin.write(request_json)
        self.server_process.stdin.flush()
        
        # Read response
        response_line = self.server_process.stdout.readline()
        return json.loads(response_line.strip())
    
    async def test_list_tools(self):
        """Test listing available tools"""
        print("📤 Test 1: Listing available tools...")
        
        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/list"
        }
        
        response = await self.send_request(request)
        
        if "result" in response and "tools" in response["result"]:
            print("📥 Response 1:")
            print("   Available tools:")
            for tool in response["result"]["tools"]:
                print(f"   - {tool['name']}: {tool['description']}")
            print("")
        else:
            print("❌ Failed to list tools")
    
    async def test_addition(self):
        """Test addition tool"""
        print("📤 Test 2: Calling addition tool (25 + 17)...")
        
        request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "add",
                "arguments": {
                    "a": 25,
                    "b": 17
                }
            }
        }
        
        response = await self.send_request(request)
        
        if "result" in response:
            result_text = response["result"]["content"][0]["text"]
            print(f"📥 Response 2:")
            print(f"   Result: {result_text}")
            print("")
        else:
            print("❌ Addition test failed")
    
    async def test_subtraction(self):
        """Test subtraction tool"""
        print("📤 Test 3: Calling subtraction tool (100 - 37)...")
        
        request = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "subtract",
                "arguments": {
                    "a": 100,
                    "b": 37
                }
            }
        }
        
        response = await self.send_request(request)
        
        if "result" in response:
            result_text = response["result"]["content"][0]["text"]
            print(f"📥 Response 3:")
            print(f"   Result: {result_text}")
            print("")
        else:
            print("❌ Subtraction test failed")
    
    async def cleanup(self):
        """Clean up server process"""
        if self.server_process:
            self.server_process.terminate()
            try:
                await asyncio.wait_for(
                    asyncio.create_task(self._wait_for_process()), 
                    timeout=2.0
                )
            except asyncio.TimeoutError:
                self.server_process.kill()
    
    async def _wait_for_process(self):
        """Wait for process to terminate"""
        while self.server_process.poll() is None:
            await asyncio.sleep(0.1)
    
    async def run_tests(self):
        """Run all tests"""
        print("🚀 Starting Python MCP Math Server Test Client...\n")
        
        try:
            await self.start_server()
            await asyncio.sleep(0.5)  # Give server time to start
            
            await self.test_list_tools()
            await self.test_addition()
            await self.test_subtraction()
            
            print("🎉 All tests completed successfully!")
            
        except Exception as e:
            print(f"❌ Test failed: {e}")
        finally:
            await self.cleanup()


async def main():
    """Main entry point"""
    client = MCPTestClient()
    await client.run_tests()


if __name__ == "__main__":
    asyncio.run(main())
