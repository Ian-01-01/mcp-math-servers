#!/usr/bin/env node

import { spawn } from 'child_process';

/**
 * Command-line calculator using MCP Math Server
 * Usage: node calc.js add 5 3
 *        node calc.js subtract 10 4
 */

function showUsage() {
  console.log('🧮 MCP Math Calculator - Command Line Interface');
  console.log('==============================================\n');
  console.log('Usage:');
  console.log('  node calc.js add <number1> <number2>');
  console.log('  node calc.js subtract <number1> <number2>');
  console.log('');
  console.log('Examples:');
  console.log('  node calc.js add 15 27        # Adds 15 + 27');
  console.log('  node calc.js subtract 100 30  # Subtracts 100 - 30');
  console.log('');
}

function calculateMCP(operation, a, b) {
  return new Promise((resolve, reject) => {
    // Start the MCP server
    const server = spawn('node', ['index.js'], {
      stdio: ['pipe', 'pipe', 'pipe']
    });

    let hasResult = false;

    server.stderr.on('data', (data) => {
      const message = data.toString().trim();
      if (message.includes('Math MCP Server running')) {
        // Server is ready, send the request
        const request = {
          jsonrpc: '2.0',
          id: 1,
          method: 'tools/call',
          params: {
            name: operation,
            arguments: { a: parseFloat(a), b: parseFloat(b) }
          }
        };

        server.stdin.write(JSON.stringify(request) + '\n');
      }
    });

    server.stdout.on('data', (data) => {
      try {
        const response = JSON.parse(data.toString().trim());
        if (response.result && response.result.content && !hasResult) {
          hasResult = true;
          const result = response.result.content[0].text;
          server.kill();
          resolve(result);
        }
      } catch (e) {
        // Ignore parsing errors
      }
    });

    server.on('error', (error) => {
      server.kill();
      reject(error);
    });

    // Timeout after 5 seconds
    setTimeout(() => {
      if (!hasResult) {
        server.kill();
        reject(new Error('Operation timed out'));
      }
    }, 5000);
  });
}

async function main() {
  const args = process.argv.slice(2);

  if (args.length !== 3) {
    showUsage();
    process.exit(1);
  }

  const [operation, num1, num2] = args;

  // Validate operation
  if (!['add', 'subtract'].includes(operation)) {
    console.log('❌ Error: Operation must be "add" or "subtract"\n');
    showUsage();
    process.exit(1);
  }

  // Validate numbers
  const a = parseFloat(num1);
  const b = parseFloat(num2);

  if (isNaN(a) || isNaN(b)) {
    console.log('❌ Error: Both arguments must be valid numbers\n');
    showUsage();
    process.exit(1);
  }

  try {
    console.log(`🔄 Calculating: ${a} ${operation === 'add' ? '+' : '-'} ${b}...`);
    const result = await calculateMCP(operation, a, b);
    console.log(`🎯 ${result}`);
  } catch (error) {
    console.error('❌ Error:', error.message);
    process.exit(1);
  }
}

main();
