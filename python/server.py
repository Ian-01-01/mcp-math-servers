#!/usr/bin/env python3
"""
Math MCP Server - Python Implementation
Provides tools for mathematical operations and CSV data management
"""

import asyncio
import csv
import json
import os
import random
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
            },
            "create_csv": {
                "name": "create_csv",
                "description": "Create a CSV file with random data",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "filename": {
                            "type": "string",
                            "description": "Name of the CSV file to create (e.g., 'data.csv')"
                        },
                        "rows": {
                            "type": "number",
                            "description": "Number of rows to generate",
                            "default": 100
                        },
                        "columns": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Column names for the CSV",
                            "default": ["id", "name", "age", "score", "category"]
                        }
                    },
                    "required": ["filename"]
                }
            },
            "read_csv": {
                "name": "read_csv",
                "description": "Read and display CSV file data",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "filename": {
                            "type": "string",
                            "description": "Name of the CSV file to read"
                        },
                        "limit": {
                            "type": "number",
                            "description": "Maximum number of rows to display",
                            "default": 10
                        }
                    },
                    "required": ["filename"]
                }
            },
            "csv_stats": {
                "name": "csv_stats",
                "description": "Get statistics about a CSV file",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "filename": {
                            "type": "string",
                            "description": "Name of the CSV file to analyze"
                        }
                    },
                    "required": ["filename"]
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
    
    def handle_create_csv(self, arguments: Dict[str, Any]) -> str:
        """Create a CSV file with random data"""
        try:
            filename = arguments.get("filename", "data.csv")
            rows = int(arguments.get("rows", 100))
            columns = arguments.get("columns", ["id", "name", "age", "score", "category"])
            
            # Ensure filename ends with .csv
            if not filename.endswith('.csv'):
                filename += '.csv'
            
            # Generate random data
            data = []
            names = ["Alice", "Bob", "Carol", "David", "Eve", "Frank", "Grace", "Henry", "Iris", "Jack"]
            categories = ["A", "B", "C", "D", "E"]
            
            for i in range(rows):
                row = {}
                for col in columns:
                    if col.lower() == "id":
                        row[col] = i + 1
                    elif col.lower() in ["name", "first_name", "last_name"]:
                        row[col] = random.choice(names)
                    elif col.lower() in ["age", "years"]:
                        row[col] = random.randint(18, 80)
                    elif col.lower() in ["score", "rating", "value"]:
                        row[col] = round(random.uniform(0, 100), 2)
                    elif col.lower() in ["category", "type", "group"]:
                        row[col] = random.choice(categories)
                    else:
                        # Default to random number for unknown columns
                        row[col] = round(random.uniform(1, 1000), 2)
                data.append(row)
            
            # Write to CSV file
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                if data:
                    writer = csv.DictWriter(csvfile, fieldnames=columns)
                    writer.writeheader()
                    writer.writerows(data)
            
            return f"✅ Created CSV file '{filename}' with {rows} rows and {len(columns)} columns: {', '.join(columns)}"
            
        except Exception as e:
            raise ValueError(f"Failed to create CSV: {str(e)}")
    
    def handle_read_csv(self, arguments: Dict[str, Any]) -> str:
        """Read and display CSV file data"""
        try:
            filename = arguments.get("filename", "data.csv")
            limit = int(arguments.get("limit", 10))
            
            if not os.path.exists(filename):
                raise ValueError(f"CSV file '{filename}' not found")
            
            # Read CSV data
            data = []
            with open(filename, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for i, row in enumerate(reader):
                    if i >= limit:
                        break
                    data.append(row)
            
            if not data:
                return f"📄 CSV file '{filename}' is empty"
            
            # Format output
            headers = list(data[0].keys())
            result = [f"📊 CSV Data from '{filename}' (showing first {len(data)} rows):"]
            result.append("")
            
            # Create table header
            header_line = " | ".join(f"{header:>10}" for header in headers)
            result.append(header_line)
            result.append("-" * len(header_line))
            
            # Add data rows
            for row in data:
                row_line = " | ".join(f"{str(row[header]):>10}" for header in headers)
                result.append(row_line)
            
            return "\n".join(result)
            
        except Exception as e:
            raise ValueError(f"Failed to read CSV: {str(e)}")
    
    def handle_csv_stats(self, arguments: Dict[str, Any]) -> str:
        """Get statistics about a CSV file"""
        try:
            filename = arguments.get("filename", "data.csv")
            
            if not os.path.exists(filename):
                raise ValueError(f"CSV file '{filename}' not found")
            
            # Read CSV data
            data = []
            with open(filename, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    data.append(row)
            
            if not data:
                return f"📄 CSV file '{filename}' is empty"
            
            headers = list(data[0].keys())
            total_rows = len(data)
            
            # Calculate statistics for numeric columns
            stats = []
            stats.append(f"📈 Statistics for '{filename}':")
            stats.append(f"📝 Total rows: {total_rows}")
            stats.append(f"📊 Total columns: {len(headers)}")
            stats.append(f"📋 Columns: {', '.join(headers)}")
            stats.append("")
            
            # Analyze each column
            for header in headers:
                values = [row[header] for row in data if row[header]]
                
                # Try to convert to numbers for numeric analysis
                numeric_values = []
                for val in values:
                    try:
                        numeric_values.append(float(val))
                    except (ValueError, TypeError):
                        pass
                
                if numeric_values:
                    avg = sum(numeric_values) / len(numeric_values)
                    min_val = min(numeric_values)
                    max_val = max(numeric_values)
                    stats.append(f"🔢 {header}: avg={avg:.2f}, min={min_val}, max={max_val}")
                else:
                    unique_values = len(set(values))
                    stats.append(f"📝 {header}: {unique_values} unique values")
            
            return "\n".join(stats)
            
        except Exception as e:
            raise ValueError(f"Failed to analyze CSV: {str(e)}")
    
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
                elif tool_name == "create_csv":
                    result_text = self.handle_create_csv(arguments)
                elif tool_name == "read_csv":
                    result_text = self.handle_read_csv(arguments)
                elif tool_name == "csv_stats":
                    result_text = self.handle_csv_stats(arguments)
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
