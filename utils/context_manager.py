"""
Context manager for MacUse.
Maintains state and context for the AI agent.
"""

from typing import Dict, List, Any, Optional
import time


class ContextManager:
    """Manages context and state for the AI agent."""
    
    def __init__(self):
        """Initialize the context manager."""
        self.context = {
            'current_app': None,
            'last_action': None,
            'action_history': [],
            'session_start': time.time(),
            'command_count': 0,
            'errors': [],
            'successful_actions': []
        }
    
    def update_context(self, key: str, value: Any):
        """
        Update a context value.
        
        Args:
            key (str): Context key
            value (Any): Value to set
        """
        self.context[key] = value
    
    def get_context(self, key: str) -> Any:
        """
        Get a context value.
        
        Args:
            key (str): Context key
            
        Returns:
            Any: Context value or None if not found
        """
        return self.context.get(key)
    
    def add_action_to_history(self, action: str, success: bool):
        """
        Add an action to the history.
        
        Args:
            action (str): Action performed
            success (bool): Whether the action was successful
        """
        action_record = {
            'action': action,
            'success': success,
            'timestamp': time.time()
        }
        self.context['action_history'].append(action_record)
        
        if success:
            self.context['successful_actions'].append(action)
        else:
            self.context['errors'].append(action)
    
    def get_action_history(self, limit: Optional[int] = None) -> List[Dict]:
        """
        Get action history.
        
        Args:
            limit (Optional[int]): Maximum number of actions to return
            
        Returns:
            List[Dict]: Action history
        """
        history = self.context['action_history']
        if limit:
            return history[-limit:]
        return history
    
    def get_session_stats(self) -> Dict[str, Any]:
        """
        Get session statistics.
        
        Returns:
            Dict[str, Any]: Session statistics
        """
        total_actions = len(self.context['action_history'])
        successful_actions = len(self.context['successful_actions'])
        errors = len(self.context['errors'])
        session_duration = time.time() - self.context['session_start']
        
        return {
            'total_actions': total_actions,
            'successful_actions': successful_actions,
            'errors': errors,
            'success_rate': (successful_actions / total_actions * 100) if total_actions > 0 else 0,
            'session_duration': session_duration,
            'current_app': self.context['current_app']
        }
    
    def set_current_app(self, app_name: str):
        """
        Set the current application.
        
        Args:
            app_name (str): Name of the current application
        """
        self.context['current_app'] = app_name
    
    def get_current_app(self) -> Optional[str]:
        """
        Get the current application.
        
        Returns:
            Optional[str]: Current application name
        """
        return self.context['current_app']
    
    def increment_command_count(self):
        """Increment the command counter."""
        self.context['command_count'] += 1
    
    def get_command_count(self) -> int:
        """
        Get the total command count.
        
        Returns:
            int: Total number of commands executed
        """
        return self.context['command_count']
    
    def clear_history(self):
        """Clear action history."""
        self.context['action_history'] = []
        self.context['successful_actions'] = []
        self.context['errors'] = []
    
    def get_recent_errors(self, limit: int = 5) -> List[str]:
        """
        Get recent errors.
        
        Args:
            limit (int): Maximum number of errors to return
            
        Returns:
            List[str]: Recent errors
        """
        return self.context['errors'][-limit:]
    
    def is_first_run(self) -> bool:
        """
        Check if this is the first run.
        
        Returns:
            bool: True if first run, False otherwise
        """
        return self.context['command_count'] == 0 