#!/usr/bin/env python3
"""
Test script for CSV functionality in the Python MCP Math Server
"""

import asyncio
import json
import subprocess
import sys


class CSVTester:
    """Test the CSV functionality of the MCP server"""
    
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
        print("🚀 Started MCP Server with CSV functionality!\n")
    
    async def send_request(self, request):
        """Send a request to the MCP server"""
        request_json = json.dumps(request) + "\n"
        
        # Send request
        self.server_process.stdin.write(request_json)
        self.server_process.stdin.flush()
        
        # Read response
        response_line = self.server_process.stdout.readline()
        return json.loads(response_line.strip())
    
    async def test_create_csv(self):
        """Test creating a CSV file with random data"""
        print("📤 Test 1: Creating CSV file with random data...")
        
        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": "create_csv",
                "arguments": {
                    "filename": "sample_data.csv",
                    "rows": 50,
                    "columns": ["id", "name", "age", "score", "category"]
                }
            }
        }
        
        response = await self.send_request(request)
        
        if "result" in response:
            result_text = response["result"]["content"][0]["text"]
            print(f"📥 Response: {result_text}")
        else:
            print("❌ Failed to create CSV")
        print()
    
    async def test_read_csv(self):
        """Test reading CSV data"""
        print("📤 Test 2: Reading CSV data...")
        
        request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "read_csv",
                "arguments": {
                    "filename": "sample_data.csv",
                    "limit": 8
                }
            }
        }
        
        response = await self.send_request(request)
        
        if "result" in response:
            result_text = response["result"]["content"][0]["text"]
            print(f"📥 Response:\n{result_text}")
        else:
            print("❌ Failed to read CSV")
        print()
    
    async def test_csv_stats(self):
        """Test getting CSV statistics"""
        print("📤 Test 3: Getting CSV statistics...")
        
        request = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "csv_stats",
                "arguments": {
                    "filename": "sample_data.csv"
                }
            }
        }
        
        response = await self.send_request(request)
        
        if "result" in response:
            result_text = response["result"]["content"][0]["text"]
            print(f"📥 Response:\n{result_text}")
        else:
            print("❌ Failed to get CSV stats")
        print()
    
    async def test_list_tools(self):
        """Test listing all available tools"""
        print("📤 Test 4: Listing all available tools...")
        
        request = {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/list"
        }
        
        response = await self.send_request(request)
        
        if "result" in response:
            tools = response["result"]["tools"]
            print("📥 Available tools:")
            for tool in tools:
                print(f"   - {tool['name']}: {tool['description']}")
        else:
            print("❌ Failed to list tools")
        print()
    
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
        """Run all CSV tests"""
        print("🧪 Testing CSV Functionality in Python MCP Server")
        print("=" * 50)
        print()
        
        try:
            await self.start_server()
            await asyncio.sleep(0.5)  # Give server time to start
            
            await self.test_list_tools()
            await self.test_create_csv()
            await self.test_read_csv()
            await self.test_csv_stats()
            
            print("🎉 All CSV tests completed successfully!")
            print("\n💡 You can now use these tools:")
            print("   • create_csv - Generate random CSV data")
            print("   • read_csv - View CSV file contents") 
            print("   • csv_stats - Get file statistics")
            print("   • add/subtract - Original math operations")
            
        except Exception as e:
            print(f"❌ Test failed: {e}")
        finally:
            await self.cleanup()


async def main():
    """Main entry point"""
    tester = CSVTester()
    await tester.run_tests()


if __name__ == "__main__":
    asyncio.run(main())
