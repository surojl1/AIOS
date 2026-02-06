"""
Command Line Interface for AIOS
Provides an interactive CLI for users to interact with the AIOS.
"""
import asyncio
import sys
import json
from typing import Optional
import logging
from ..orchestrator.task_orchestrator import TaskOrchestrator
from ..models.model_selector import MultiModelSelector


class AIOSCLI:
    """
    Command-line interface for the AI Operating System.
    """
    
    def __init__(self):
        """Initialize the CLI."""
        self.setup_logging()
        self.logger = logging.getLogger("AIOS.CLI")
        
        # Initialize model selector and orchestrator
        self.model_selector = MultiModelSelector()
        self.orchestrator = TaskOrchestrator(self.model_selector)
        
        self.running = False
    
    def setup_logging(self):
        """Configure logging for the CLI."""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
    
    def print_banner(self):
        """Print AIOS welcome banner."""
        banner = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║     █████╗ ██╗ ██████╗ ███████╗                         ║
║    ██╔══██╗██║██╔═══██╗██╔════╝                         ║
║    ███████║██║██║   ██║███████╗                         ║
║    ██╔══██║██║██║   ██║╚════██║                         ║
║    ██║  ██║██║╚██████╔╝███████║                         ║
║    ╚═╝  ╚═╝╚═╝ ╚═════╝ ╚══════╝                         ║
║                                                           ║
║    AI Operating System - MVP v0.1.0                      ║
║    Powered by AI Agents                                  ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
        """
        print(banner)
        print("\nWelcome to AIOS! Your AI-powered development assistant.\n")
        
        # Show available providers
        providers = self.model_selector.get_available_providers()
        if providers:
            print(f"✓ Available LLM providers: {', '.join(providers)}")
        else:
            print("⚠ No LLM providers configured. Using fallback mode.")
            print("  Set OPENAI_API_KEY or ANTHROPIC_API_KEY to enable AI features.\n")
    
    def print_help(self):
        """Print help information."""
        help_text = """
Available Commands:
  help          - Show this help message
  status        - Show agent status
  history       - Show execution history
  clear         - Clear the screen
  exit/quit     - Exit AIOS
  
Examples:
  "Create a Python web scraper for extracting article titles"
  "Generate unit tests for my calculator function"
  "Optimize this code for better performance"
  
Just type your request in natural language!
        """
        print(help_text)
    
    async def process_command(self, user_input: str) -> bool:
        """
        Process a user command.
        
        Args:
            user_input: User's input string
            
        Returns:
            False if should exit, True otherwise
        """
        user_input = user_input.strip()
        
        if not user_input:
            return True
        
        # Handle special commands
        if user_input.lower() in ['exit', 'quit']:
            print("\nThank you for using AIOS! Goodbye! 👋")
            return False
        
        elif user_input.lower() == 'help':
            self.print_help()
            return True
        
        elif user_input.lower() == 'status':
            self.show_status()
            return True
        
        elif user_input.lower() == 'history':
            self.show_history()
            return True
        
        elif user_input.lower() == 'clear':
            import os
            os.system('clear' if sys.platform != 'win32' else 'cls')
            self.print_banner()
            return True
        
        # Process as a task request
        await self.process_task(user_input)
        return True
    
    async def process_task(self, user_input: str):
        """
        Process a task request.
        
        Args:
            user_input: User's task description
        """
        print("\n🤖 Processing your request...\n")
        
        try:
            result = await self.orchestrator.process_request(user_input)
            self.display_result(result)
        
        except Exception as e:
            self.logger.error(f"Error processing task: {e}")
            print(f"\n❌ Error: {e}\n")
    
    def display_result(self, result: dict):
        """
        Display the task execution result.
        
        Args:
            result: Result dictionary from orchestrator
        """
        print("=" * 60)
        print(f"Task Type: {result.get('task_type', 'Unknown')}")
        print(f"Confidence: {result.get('classification', {}).get('confidence', 0):.2f}")
        print("=" * 60)
        
        steps = result.get('steps', [])
        
        for i, step in enumerate(steps, 1):
            print(f"\n📋 Step {i}: {step.get('agent', 'Unknown Agent')}")
            
            if step.get('success'):
                print("✓ Status: Success")
                
                # Display code if generated
                if 'code' in step:
                    print(f"\n💻 Generated Code ({step.get('language', 'unknown')}):")
                    print("-" * 60)
                    print(step['code'])
                    print("-" * 60)
                
                # Display test code if generated
                if 'test_code' in step:
                    print(f"\n🧪 Generated Tests:")
                    print("-" * 60)
                    print(step['test_code'])
                    print("-" * 60)
                
                # Display optimization suggestions
                if 'suggestions' in step:
                    print(f"\n💡 Optimization Suggestions:")
                    print(step['suggestions'])
            
            else:
                print(f"✗ Status: Failed")
                if 'error' in step:
                    print(f"Error: {step['error']}")
                if 'message' in step:
                    print(f"Message: {step['message']}")
        
        print("\n" + "=" * 60 + "\n")
    
    def show_status(self):
        """Show current agent status."""
        status = self.orchestrator.get_agent_status()
        print("\n📊 Agent Status:")
        print("-" * 40)
        for agent, state in status.items():
            print(f"  {agent:20} : {state}")
        print("-" * 40 + "\n")
    
    def show_history(self):
        """Show execution history."""
        history = self.orchestrator.get_execution_history()
        
        if not history:
            print("\n📜 No execution history yet.\n")
            return
        
        print("\n📜 Execution History:")
        print("-" * 60)
        for i, entry in enumerate(history[-5:], 1):  # Show last 5
            print(f"\n{i}. {entry['user_input']}")
            print(f"   Task Type: {entry['classification']['task_type']}")
            print(f"   Steps: {len(entry['result'].get('steps', []))}")
        print("-" * 60 + "\n")
    
    async def run(self):
        """Run the interactive CLI."""
        self.running = True
        self.print_banner()
        self.print_help()
        
        print("\nType 'help' for available commands or start describing your task!\n")
        
        while self.running:
            try:
                user_input = input("AIOS> ")
                should_continue = await self.process_command(user_input)
                if not should_continue:
                    self.running = False
            
            except KeyboardInterrupt:
                print("\n\nInterrupted. Type 'exit' to quit or continue working.\n")
                continue
            
            except EOFError:
                print("\n\nExiting AIOS...")
                break
            
            except Exception as e:
                self.logger.error(f"Unexpected error: {e}")
                print(f"\n❌ Unexpected error: {e}\n")


async def main():
    """Main entry point for the CLI."""
    cli = AIOSCLI()
    await cli.run()


if __name__ == "__main__":
    asyncio.run(main())
