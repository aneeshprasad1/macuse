#!/usr/bin/env python3
"""
MacUse - AI Agent for macOS Control
Main entry point for the application.
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from interface.text_interface import TextInterface
from accessibility.element_finder import ElementFinder
from accessibility.action_executor import ActionExecutor
from ai.command_parser import CommandParser
from utils.context_manager import ContextManager


def main():
    """Main entry point for MacUse."""
    print("🤖 MacUse - AI Agent for macOS Control")
    print("Type 'quit' or 'exit' to stop the application")
    print("Type 'help' for available commands")
    print("-" * 50)
    
    # Initialize components
    context_manager = ContextManager()
    element_finder = ElementFinder()
    action_executor = ActionExecutor(element_finder)
    command_parser = CommandParser(action_executor, context_manager)
    text_interface = TextInterface(command_parser)
    
    # Start the interface
    try:
        text_interface.run()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main() 