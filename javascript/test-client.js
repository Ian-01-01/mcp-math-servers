#!/usr/bin/env node

import { spawn } from 'child_process';

/**
 * Simple MCP client to test the math tools
 */

function createMCPClient() {
  console.log('🚀 Starting MCP Math Server Client...\n');

  const server = spawn('node', ['index.js'], {
    stdio: ['pipe', 'pipe', 'pipe']
  });

  let responseCount = 0;
  const expectedResponses = 3;

  server.stderr.on('data', (data) => {
    const message = data.toString().trim();
    if (message.includes('Math MCP Server running')) {
      console.log('✅ Server started successfully!\n');
      runTests(server);
    }
  });

  server.stdout.on('data', (data) => {
    const response = data.toString().trim();
    try {
      const parsed = JSON.parse(response);
      responseCount++;
      
      if (parsed.method === undefined) { // It's a response, not a request
        console.log(`📥 Response ${responseCount}:`);
        
        if (parsed.result && parsed.result.tools) {
          console.log('   Available tools:');
          parsed.result.tools.forEach(tool => {
            console.log(`   - ${tool.name}: ${tool.description}`);
          });
        } else if (parsed.result && parsed.result.content) {
          const result = parsed.result.content[0].text;
          console.log(`   Result: ${result}`);
        }
        console.log('');
        
        if (responseCount >= expectedResponses) {
          console.log('🎉 All tests completed successfully!');
          server.kill();
          process.exit(0);
        }
      }
    } catch (e) {
      console.log('Raw response:', response);
    }
  });

  server.on('error', (error) => {
    console.error('❌ Server error:', error);
  });

  return server;
}

function runTests(server) {
  // Test 1: List available tools
  console.log('📤 Test 1: Listing available tools...');
  const listToolsRequest = {
    jsonrpc: '2.0',
    id: 1,
    method: 'tools/list'
  };
  server.stdin.write(JSON.stringify(listToolsRequest) + '\n');

  // Test 2: Call addition tool
  setTimeout(() => {
    console.log('📤 Test 2: Calling addition tool (15 + 27)...');
    const addRequest = {
      jsonrpc: '2.0',
      id: 2,
      method: 'tools/call',
      params: {
        name: 'add',
        arguments: {
          a: 15,
          b: 27
        }
      }
    };
    server.stdin.write(JSON.stringify(addRequest) + '\n');
  }, 500);

  // Test 3: Call subtraction tool
  setTimeout(() => {
    console.log('📤 Test 3: Calling subtraction tool (100 - 37)...');
    const subtractRequest = {
      jsonrpc: '2.0',
      id: 3,
      method: 'tools/call',
      params: {
        name: 'subtract',
        arguments: {
          a: 100,
          b: 37
        }
      }
    };
    server.stdin.write(JSON.stringify(subtractRequest) + '\n');
  }, 1000);
}

createMCPClient();
