"""MCP tool for generating LaTeX resumes."""

import logging
from pathlib import Path

from services.resume_service import ResumeService
from utils.exceptions import LaTeXMCPError


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def generate_resume_tool(context_path: str, output_dir: str, compile_pdf: bool = False) -> str:
    """
    MCP tool to generate a LaTeX resume from JSON profile data.

    This tool provides a Model Context Protocol interface for generating
    LaTeX resumes from structured JSON profile data.

    Args:
        context_path: Path to JSON file containing resume data.
        output_dir: Directory where outputs (.tex/.pdf) will be saved.
        compile_pdf: If True, compile the .tex to .pdf format.

    Returns:
        Path to the generated .tex or .pdf file.

    Raises:
        LaTeXMCPError: For various error conditions during resume generation.
    """
    try:
        # Initialize the resume service
        service = ResumeService()
        
        # Generate the resume
        result_path = service.generate_resume(
            context_path=context_path,
            output_dir=output_dir,
            compile_pdf=compile_pdf
        )
        
        logger.info(f"Resume generation completed successfully: {result_path}")
        return result_path
        
    except LaTeXMCPError:
        # Re-raise our custom exceptions as-is
        raise
    except Exception as e:
        # Wrap unexpected exceptions
        logger.error(f"Unexpected error during resume generation: {e}")
        raise LaTeXMCPError(f"Resume generation failed: {e}") from e
