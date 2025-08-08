"""
Command parser for natural language processing.
Maps natural language commands to executable actions.
"""

import re
from typing import Dict, List, Tuple, Optional


class CommandParser:
    """Parses natural language commands into executable actions."""
    
    def __init__(self, action_executor, context_manager):
        """
        Initialize the command parser.
        
        Args:
            action_executor: ActionExecutor instance
            context_manager: ContextManager instance
        """
        self.action_executor = action_executor
        self.context_manager = context_manager
        self._setup_command_patterns()
    
    def _setup_command_patterns(self):
        """Setup regex patterns for command matching."""
        self.command_patterns = {
            'click': [
                r'click\s+(?:on\s+)?([^\s]+(?:\s+[^\s]+)*)',
                r'press\s+(?:on\s+)?([^\s]+(?:\s+[^\s]+)*)',
                r'select\s+([^\s]+(?:\s+[^\s]+)*)'
            ],
            'type': [
                r'type\s+["\']([^"\']+)["\']',
                r'type\s+([^\s]+(?:\s+[^\s]+)*)',
                r'enter\s+["\']([^"\']+)["\']',
                r'enter\s+([^\s]+(?:\s+[^\s]+)*)'
            ],
            'open_app': [
                r'open\s+([^\s]+(?:\s+[^\s]+)*)',
                r'launch\s+([^\s]+(?:\s+[^\s]+)*)',
                r'start\s+([^\s]+(?:\s+[^\s]+)*)'
            ],
            'scroll': [
                r'scroll\s+(up|down|left|right)',
                r'move\s+(up|down|left|right)'
            ],
            'press_key': [
                r'press\s+(return|tab|escape|space|enter)',
                r'hit\s+(return|tab|escape|space|enter)'
            ],
            'list_apps': [
                r'list\s+apps',
                r'show\s+apps',
                r'what\s+apps\s+are\s+running'
            ],
            'help': [
                r'help',
                r'what\s+can\s+you\s+do',
                r'commands'
            ]
        }
    
    def parse_command(self, command: str) -> Tuple[str, Dict]:
        """
        Parse a natural language command.
        
        Args:
            command (str): Natural language command
            
        Returns:
            Tuple[str, Dict]: Action type and parameters
        """
        command = command.lower().strip()
        
        # Check for quit/exit commands
        if command in ['quit', 'exit', 'bye']:
            return 'quit', {}
        
        # Try to match command patterns
        for action_type, patterns in self.command_patterns.items():
            for pattern in patterns:
                match = re.search(pattern, command)
                if match:
                    return self._extract_action(action_type, match, command)
        
        # If no pattern matches, return unknown
        return 'unknown', {'command': command}
    
    def _extract_action(self, action_type: str, match, original_command: str) -> Tuple[str, Dict]:
        """
        Extract action parameters from regex match.
        
        Args:
            action_type (str): Type of action
            match: Regex match object
            original_command (str): Original command string
            
        Returns:
            Tuple[str, Dict]: Action type and parameters
        """
        if action_type == 'click':
            element_name = match.group(1)
            return 'click', {'element_name': element_name}
        
        elif action_type == 'type':
            text = match.group(1)
            return 'type', {'text': text}
        
        elif action_type == 'open_app':
            app_name = match.group(1)
            return 'open_app', {'app_name': app_name}
        
        elif action_type == 'scroll':
            direction = match.group(1)
            return 'scroll', {'direction': direction}
        
        elif action_type == 'press_key':
            key = match.group(1)
            return 'press_key', {'key': key}
        
        elif action_type == 'list_apps':
            return 'list_apps', {}
        
        elif action_type == 'help':
            return 'help', {}
        
        return 'unknown', {'command': original_command}
    
    def execute_command(self, command: str) -> bool:
        """
        Parse and execute a command.
        
        Args:
            command (str): Natural language command
            
        Returns:
            bool: True if successful, False otherwise
        """
        action_type, params = self.parse_command(command)
        
        if action_type == 'quit':
            return 'quit'
        
        elif action_type == 'click':
            return self.action_executor.click_element(params['element_name'])
        
        elif action_type == 'type':
            return self.action_executor.type_text(params['text'])
        
        elif action_type == 'open_app':
            return self.action_executor.open_application(params['app_name'])
        
        elif action_type == 'scroll':
            return self.action_executor.scroll_direction(params['direction'])
        
        elif action_type == 'press_key':
            return self.action_executor.press_key(params['key'])
        
        elif action_type == 'list_apps':
            apps = self.action_executor.list_running_applications()
            if apps:
                print("📱 Running applications:")
                for app in apps:
                    print(f"  • {app}")
            else:
                print("❌ No running applications found")
            return True
        
        elif action_type == 'help':
            self._show_help()
            return True
        
        else:
            print(f"❌ Unknown command: '{command}'")
            print("Type 'help' for available commands")
            return False
    
    def _show_help(self):
        """Show help information."""
        help_text = """
🤖 MacUse Commands:

Basic Actions:
  • "click [element]" - Click on an element
  • "type 'text'" - Type text into focused element
  • "open [app]" - Open an application
  • "scroll up/down/left/right" - Scroll in direction
  • "press return/tab/escape/space" - Press a key

Information:
  • "list apps" - Show running applications
  • "help" - Show this help

System:
  • "quit" or "exit" - Exit the application

Examples:
  • "click Chrome"
  • "type 'hello world'"
  • "open Finder"
  • "scroll down"
  • "press return"
        """
        print(help_text) 