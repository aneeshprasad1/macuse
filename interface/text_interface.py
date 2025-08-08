"""
Text interface for MacUse.
Provides a simple command-line interface for user interaction.
"""

import sys
from typing import Optional


class TextInterface:
    """Simple text-based interface for MacUse."""
    
    def __init__(self, command_parser):
        """
        Initialize the text interface.
        
        Args:
            command_parser: CommandParser instance
        """
        self.command_parser = command_parser
        self.running = True
    
    def run(self):
        """Run the text interface loop."""
        while self.running:
            try:
                # Get user input
                command = self._get_user_input()
                
                if not command.strip():
                    continue
                
                # Execute the command
                result = self.command_parser.execute_command(command)
                
                # Check if we should quit
                if result == 'quit':
                    self.running = False
                    break
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except EOFError:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Unexpected error: {e}")
    
    def _get_user_input(self) -> str:
        """
        Get user input with a prompt.
        
        Returns:
            str: User input
        """
        try:
            return input("🤖 MacUse > ")
        except (KeyboardInterrupt, EOFError):
            raise
    
    def display_welcome(self):
        """Display welcome message."""
        welcome = """
🤖 Welcome to MacUse!

MacUse is an AI agent that can control your macOS system through natural language commands.

Available commands:
  • "help" - Show all available commands
  • "list apps" - Show running applications
  • "open [app]" - Open an application
  • "click [element]" - Click on an element
  • "type 'text'" - Type text
  • "scroll up/down/left/right" - Scroll
  • "press return/tab/escape/space" - Press a key
  • "quit" or "exit" - Exit MacUse

Try typing "help" to see all available commands!
        """
        print(welcome)
    
    def display_error(self, error: str):
        """
        Display an error message.
        
        Args:
            error (str): Error message to display
        """
        print(f"❌ Error: {error}")
    
    def display_success(self, message: str):
        """
        Display a success message.
        
        Args:
            message (str): Success message to display
        """
        print(f"✅ {message}")
    
    def display_info(self, message: str):
        """
        Display an info message.
        
        Args:
            message (str): Info message to display
        """
        print(f"ℹ️  {message}") 