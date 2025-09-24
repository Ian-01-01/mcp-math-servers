#!/usr/bin/env node

import { spawn } from 'child_process';

/**
 * Simple test script for the Math MCP Server
 */

function testMCPServer() {
  console.log('Starting Math MCP Server test...\n');

  const server = spawn('node', ['index.js'], {
    stdio: ['pipe', 'pipe', 'pipe']
  });

  let output = '';
  let hasStarted = false;

  server.stderr.on('data', (data) => {
    const message = data.toString();
    console.log('Server stderr:', message);
    if (message.includes('Math MCP Server running')) {
      hasStarted = true;
      console.log('✅ Server started successfully!\n');
      
      // Test listing tools
      testListTools(server);
    }
  });

  server.stdout.on('data', (data) => {
    output += data.toString();
    console.log('Server stdout:', data.toString());
  });

  server.on('error', (error) => {
    console.error('❌ Server error:', error);
  });

  // Give the server 3 seconds to start
  setTimeout(() => {
    if (!hasStarted) {
      console.log('⚠️  Server may not have started properly');
    }
    server.kill();
    process.exit(0);
  }, 3000);
}

function testListTools(server) {
  console.log('Testing list_tools request...');
  
  const listToolsRequest = {
    jsonrpc: '2.0',
    id: 1,
    method: 'tools/list'
  };

  server.stdin.write(JSON.stringify(listToolsRequest) + '\n');

  setTimeout(() => {
    console.log('Testing add tool...');
    
    const addRequest = {
      jsonrpc: '2.0',
      id: 2,
      method: 'tools/call',
      params: {
        name: 'add',
        arguments: {
          a: 5,
          b: 3
        }
      }
    };

    server.stdin.write(JSON.stringify(addRequest) + '\n');

    setTimeout(() => {
      console.log('Testing subtract tool...');
      
      const subtractRequest = {
        jsonrpc: '2.0',
        id: 3,
        method: 'tools/call',
        params: {
          name: 'subtract',
          arguments: {
            a: 10,
            b: 4
          }
        }
      };

      server.stdin.write(JSON.stringify(subtractRequest) + '\n');
    }, 1000);
  }, 1000);
}

testMCPServer();
