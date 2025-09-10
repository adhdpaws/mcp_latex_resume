"""Utility functions for LaTeX processing."""

import re
from typing import Any


def escape_latex(value: Any) -> Any:
    """
    Escape LaTeX special characters in a string.
    
    Args:
        value: The value to escape. If not a string, returns as-is.
        
    Returns:
        The escaped string or the original value if not a string.
    """
    if not isinstance(value, str):
        return value
    
    latex_special_chars = {
        '&': r'\&',
        '%': r'\%', 
        '$': r'\$',
        '#': r'\#',
        '_': r'\_',
        '{': r'\{',
        '}': r'\}',
        '~': r'\textasciitilde{}',
        '^': r'\textasciicircum{}',
        '\\': r'\textbackslash{}',
    }
    
    # Create regex pattern for all special characters
    pattern = '|'.join(re.escape(char) for char in latex_special_chars.keys())
    regex = re.compile(pattern)
    
    return regex.sub(lambda match: latex_special_chars[match.group()], value)
