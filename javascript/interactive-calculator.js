#!/usr/bin/env node

import { spawn } from 'child_process';
import readline from 'readline';

/**
 * Interactive Calculator using MCP Math Server
 * Allows you to input your own values for addition and subtraction
 */

class InteractiveCalculator {
  constructor() {
    this.rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
    
    this.server = null;
    this.requestId = 1;
  }

  async start() {
    console.log('🧮 Interactive MCP Math Calculator');
    console.log('==================================\n');

    // Start the MCP server
    this.server = spawn('node', ['index.js'], {
      stdio: ['pipe', 'pipe', 'pipe']
    });

    this.server.stderr.on('data', (data) => {
      const message = data.toString().trim();
      if (message.includes('Math MCP Server running')) {
        console.log('✅ MCP Server started successfully!\n');
        this.showMenu();
      }
    });

    this.server.stdout.on('data', (data) => {
      try {
        const response = JSON.parse(data.toString().trim());
        if (response.result && response.result.content) {
          const result = response.result.content[0].text;
          console.log(`\n🎯 Result: ${result}\n`);
          this.showMenu();
        }
      } catch (e) {
        // Ignore parsing errors
      }
    });

    this.server.on('error', (error) => {
      console.error('❌ Server error:', error);
      this.cleanup();
    });
  }

  showMenu() {
    console.log('Choose an operation:');
    console.log('1. Addition (a + b)');
    console.log('2. Subtraction (a - b)');
    console.log('3. Quit');
    console.log('');

    this.rl.question('Enter your choice (1-3): ', (choice) => {
      switch (choice.trim()) {
        case '1':
          this.getAdditionInputs();
          break;
        case '2':
          this.getSubtractionInputs();
          break;
        case '3':
          this.cleanup();
          break;
        default:
          console.log('❌ Invalid choice. Please enter 1, 2, or 3.\n');
          this.showMenu();
      }
    });
  }

  getAdditionInputs() {
    console.log('\n➕ Addition Operation');
    this.rl.question('Enter first number (a): ', (a) => {
      this.rl.question('Enter second number (b): ', (b) => {
        this.callAddition(parseFloat(a), parseFloat(b));
      });
    });
  }

  getSubtractionInputs() {
    console.log('\n➖ Subtraction Operation');
    this.rl.question('Enter first number (a): ', (a) => {
      this.rl.question('Enter second number (b): ', (b) => {
        this.callSubtraction(parseFloat(a), parseFloat(b));
      });
    });
  }

  callAddition(a, b) {
    if (isNaN(a) || isNaN(b)) {
      console.log('❌ Invalid numbers. Please try again.\n');
      this.showMenu();
      return;
    }

    console.log(`\n📤 Calculating: ${a} + ${b}...`);
    
    const request = {
      jsonrpc: '2.0',
      id: this.requestId++,
      method: 'tools/call',
      params: {
        name: 'add',
        arguments: { a, b }
      }
    };

    this.server.stdin.write(JSON.stringify(request) + '\n');
  }

  callSubtraction(a, b) {
    if (isNaN(a) || isNaN(b)) {
      console.log('❌ Invalid numbers. Please try again.\n');
      this.showMenu();
      return;
    }

    console.log(`\n📤 Calculating: ${a} - ${b}...`);
    
    const request = {
      jsonrpc: '2.0',
      id: this.requestId++,
      method: 'tools/call',
      params: {
        name: 'subtract',
        arguments: { a, b }
      }
    };

    this.server.stdin.write(JSON.stringify(request) + '\n');
  }

  cleanup() {
    console.log('\n👋 Thanks for using the MCP Math Calculator!');
    if (this.server) {
      this.server.kill();
    }
    this.rl.close();
    process.exit(0);
  }
}

// Handle Ctrl+C gracefully
process.on('SIGINT', () => {
  console.log('\n\n👋 Goodbye!');
  process.exit(0);
});

// Start the interactive calculator
const calculator = new InteractiveCalculator();
calculator.start();
