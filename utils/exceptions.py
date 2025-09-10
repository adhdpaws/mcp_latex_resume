"""Custom exceptions for the LaTeX MCP Server."""


class LaTeXMCPError(Exception):
    """Base exception for LaTeX MCP Server errors."""
    pass


class TemplateNotFoundError(LaTeXMCPError):
    """Raised when a required template file is not found."""
    pass


class ProfileNotFoundError(LaTeXMCPError):
    """Raised when a profile JSON file is not found."""
    pass


class InvalidProfileDataError(LaTeXMCPError):
    """Raised when profile data is invalid or malformed."""
    pass


class LaTeXCompilationError(LaTeXMCPError):
    """Raised when LaTeX compilation fails."""
    pass


class FileOperationError(LaTeXMCPError):
    """Raised when file operations fail."""
    pass
