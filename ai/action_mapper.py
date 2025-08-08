"""
Action mapper for MacUse.
Maps parsed commands to specific accessibility actions.
"""

from typing import Dict, Any, Optional


class ActionMapper:
    """Maps parsed commands to accessibility actions."""
    
    def __init__(self):
        """Initialize the action mapper."""
        self.action_mappings = {
            'click': self._map_click_action,
            'type': self._map_type_action,
            'open_app': self._map_open_app_action,
            'scroll': self._map_scroll_action,
            'press_key': self._map_press_key_action
        }
    
    def map_action(self, action_type: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Map a parsed action to specific accessibility parameters.
        
        Args:
            action_type (str): Type of action
            params (Dict[str, Any]): Action parameters
            
        Returns:
            Dict[str, Any]: Mapped action parameters
        """
        if action_type in self.action_mappings:
            return self.action_mappings[action_type](params)
        else:
            return params
    
    def _map_click_action(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Map click action parameters.
        
        Args:
            params (Dict[str, Any]): Original parameters
            
        Returns:
            Dict[str, Any]: Mapped parameters
        """
        element_name = params.get('element_name', '')
        
        # Map common element names to accessibility identifiers
        element_mappings = {
            'chrome': 'Google Chrome',
            'finder': 'Finder',
            'safari': 'Safari',
            'terminal': 'Terminal',
            'mail': 'Mail',
            'messages': 'Messages',
            'facetime': 'FaceTime',
            'photos': 'Photos',
            'music': 'Music',
            'tv': 'TV',
            'calendar': 'Calendar',
            'notes': 'Notes',
            'reminders': 'Reminders',
            'maps': 'Maps',
            'weather': 'Weather',
            'calculator': 'Calculator',
            'preferences': 'System Preferences',
            'settings': 'System Preferences'
        }
        
        mapped_name = element_mappings.get(element_name.lower(), element_name)
        
        return {
            'action': 'click',
            'element_name': mapped_name,
            'element_type': 'button',  # Default to button type
            'original_name': element_name
        }
    
    def _map_type_action(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Map type action parameters.
        
        Args:
            params (Dict[str, Any]): Original parameters
            
        Returns:
            Dict[str, Any]: Mapped parameters
        """
        text = params.get('text', '')
        
        return {
            'action': 'type',
            'text': text,
            'target': 'focused_element'  # Default to focused element
        }
    
    def _map_open_app_action(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Map open app action parameters.
        
        Args:
            params (Dict[str, Any]): Original parameters
            
        Returns:
            Dict[str, Any]: Mapped parameters
        """
        app_name = params.get('app_name', '')
        
        # Map common app names to their actual bundle identifiers
        app_mappings = {
            'chrome': 'Google Chrome',
            'finder': 'Finder',
            'safari': 'Safari',
            'terminal': 'Terminal',
            'mail': 'Mail',
            'messages': 'Messages',
            'facetime': 'FaceTime',
            'photos': 'Photos',
            'music': 'Music',
            'tv': 'TV',
            'calendar': 'Calendar',
            'notes': 'Notes',
            'reminders': 'Reminders',
            'maps': 'Maps',
            'weather': 'Weather',
            'calculator': 'Calculator',
            'preferences': 'System Preferences',
            'settings': 'System Preferences'
        }
        
        mapped_name = app_mappings.get(app_name.lower(), app_name)
        
        return {
            'action': 'open_app',
            'app_name': mapped_name,
            'original_name': app_name
        }
    
    def _map_scroll_action(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Map scroll action parameters.
        
        Args:
            params (Dict[str, Any]): Original parameters
            
        Returns:
            Dict[str, Any]: Mapped parameters
        """
        direction = params.get('direction', 'down')
        
        # Validate direction
        valid_directions = ['up', 'down', 'left', 'right']
        if direction not in valid_directions:
            direction = 'down'  # Default to down
        
        return {
            'action': 'scroll',
            'direction': direction,
            'target': 'focused_element'  # Default to focused element
        }
    
    def _map_press_key_action(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Map press key action parameters.
        
        Args:
            params (Dict[str, Any]): Original parameters
            
        Returns:
            Dict[str, Any]: Mapped parameters
        """
        key = params.get('key', 'return')
        
        # Map key names to accessibility key codes
        key_mappings = {
            'return': 'return',
            'enter': 'return',
            'tab': 'tab',
            'escape': 'escape',
            'space': 'space',
            'delete': 'delete',
            'backspace': 'delete',
            'up': 'up',
            'down': 'down',
            'left': 'left',
            'right': 'right'
        }
        
        mapped_key = key_mappings.get(key.lower(), key)
        
        return {
            'action': 'press_key',
            'key': mapped_key,
            'target': 'focused_element'  # Default to focused element
        } 