"""
Accessibility layer for macOS control.
Provides element finding and action execution capabilities.
"""

from .element_finder import ElementFinder
from .action_executor import ActionExecutor

__all__ = ['ElementFinder', 'ActionExecutor'] 