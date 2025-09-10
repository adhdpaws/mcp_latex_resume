"""Configuration settings for the LaTeX MCP Server."""

import os
from pathlib import Path
from typing import Final


class Config:
    """Configuration class with constants and settings."""
    
    # Server configuration
    DEFAULT_HOST: Final[str] = "0.0.0.0"
    DEFAULT_PORT: Final[int] = 8080
    DEFAULT_TRANSPORT: Final[str] = "streamable-http"
    
    # File paths
    PROJECT_ROOT: Final[Path] = Path(__file__).parent
    TEMPLATES_DIR: Final[Path] = PROJECT_ROOT / "templates"
    STORAGE_DIR: Final[Path] = PROJECT_ROOT / "storage"
    PROFILE_DIR: Final[Path] = STORAGE_DIR / "profile"
    OUTPUT_DIR: Final[Path] = STORAGE_DIR / "output"
    
    # LaTeX configuration
    LATEX_CLASS_FILE: Final[str] = "developercv.cls"
    RESUME_TEMPLATE: Final[str] = "resume_template.tex"
    DEFAULT_OUTPUT_FILENAME: Final[str] = "resume"
    
    # PDF compilation settings
    PDFLATEX_ARGS: Final[list[str]] = [
        "pdflatex",
        "-interaction=nonstopmode",
        "-halt-on-error"
    ]
    
    # File extensions and cleanup
    AUXILIARY_EXTENSIONS: Final[list[str]] = [".aux", ".log", ".out", ".fls", ".fdb_latexmk"]
    
    # Jinja2 template configuration
    JINJA_DELIMITERS: Final[dict[str, str]] = {
        "block_start_string": "@@",
        "block_end_string": "@@",
        "variable_start_string": "@=",
        "variable_end_string": "=@",
        "comment_start_string": "@#",
        "comment_end_string": "#@"
    }


# Singleton instance
config = Config()
