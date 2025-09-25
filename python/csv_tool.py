#!/usr/bin/env python3
"""
CSV Tool - Command line interface for CSV operations via MCP server
Usage:
    python3 csv_tool.py create <filename> [rows] [columns...]
    python3 csv_tool.py read <filename> [limit]
    python3 csv_tool.py stats <filename>
"""

import asyncio
import json
import subprocess
import sys
from typing import List, Optional


class CSVTool:
    """Command-line tool for CSV operations"""
    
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
    
    async def send_request(self, request):
        """Send a request to the MCP server"""
        request_json = json.dumps(request) + "\n"
        
        self.server_process.stdin.write(request_json)
        self.server_process.stdin.flush()
        
        response_line = self.server_process.stdout.readline()
        return json.loads(response_line.strip())
    
    async def create_csv(self, filename: str, rows: int = 100, columns: Optional[List[str]] = None):
        """Create a CSV file with random data"""
        if columns is None:
            columns = ["id", "name", "age", "score", "category"]
        
        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": "create_csv",
                "arguments": {
                    "filename": filename,
                    "rows": rows,
                    "columns": columns
                }
            }
        }
        
        response = await self.send_request(request)
        
        if "result" in response:
            result_text = response["result"]["content"][0]["text"]
            print(result_text)
        else:
            print(f"❌ Error: {response.get('error', {}).get('message', 'Unknown error')}")
    
    async def read_csv(self, filename: str, limit: int = 10):
        """Read and display CSV data"""
        request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {
                "name": "read_csv",
                "arguments": {
                    "filename": filename,
                    "limit": limit
                }
            }
        }
        
        response = await self.send_request(request)
        
        if "result" in response:
            result_text = response["result"]["content"][0]["text"]
            print(result_text)
        else:
            print(f"❌ Error: {response.get('error', {}).get('message', 'Unknown error')}")
    
    async def csv_stats(self, filename: str):
        """Get CSV statistics"""
        request = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "csv_stats",
                "arguments": {
                    "filename": filename
                }
            }
        }
        
        response = await self.send_request(request)
        
        if "result" in response:
            result_text = response["result"]["content"][0]["text"]
            print(result_text)
        else:
            print(f"❌ Error: {response.get('error', {}).get('message', 'Unknown error')}")
    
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


def show_usage():
    """Show usage information"""
    print("📊 CSV Tool - MCP Server Interface")
    print("=" * 40)
    print()
    print("Usage:")
    print("  python3 csv_tool.py create <filename> [rows] [columns...]")
    print("  python3 csv_tool.py read <filename> [limit]")
    print("  python3 csv_tool.py stats <filename>")
    print()
    print("Examples:")
    print("  python3 csv_tool.py create data.csv 100")
    print("  python3 csv_tool.py create employees.csv 50 id name department salary")
    print("  python3 csv_tool.py read data.csv 5")
    print("  python3 csv_tool.py stats data.csv")


async def main():
    """Main entry point"""
    if len(sys.argv) < 2:
        show_usage()
        return
    
    command = sys.argv[1].lower()
    
    tool = CSVTool()
    
    try:
        await tool.start_server()
        await asyncio.sleep(0.5)  # Give server time to start
        
        if command == "create":
            if len(sys.argv) < 3:
                print("❌ Error: filename required for create command")
                show_usage()
                return
            
            filename = sys.argv[2]
            rows = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 100
            columns = sys.argv[4:] if len(sys.argv) > 4 else None
            
            await tool.create_csv(filename, rows, columns)
        
        elif command == "read":
            if len(sys.argv) < 3:
                print("❌ Error: filename required for read command")
                show_usage()
                return
            
            filename = sys.argv[2]
            limit = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 10
            
            await tool.read_csv(filename, limit)
        
        elif command == "stats":
            if len(sys.argv) < 3:
                print("❌ Error: filename required for stats command")
                show_usage()
                return
            
            filename = sys.argv[2]
            await tool.csv_stats(filename)
        
        else:
            print(f"❌ Error: Unknown command '{command}'")
            show_usage()
    
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        await tool.cleanup()


if __name__ == "__main__":
    asyncio.run(main())
