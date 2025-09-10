"""Resume generation service with improved error handling and structure."""

import json
import logging
import shutil
import subprocess
from pathlib import Path
from typing import Any, Dict

from jinja2 import Environment, FileSystemLoader, TemplateNotFound

from config import config
from utils.exceptions import (
    FileOperationError,
    InvalidProfileDataError,
    LaTeXCompilationError,
    ProfileNotFoundError,
    TemplateNotFoundError,
)
from utils.latex_utils import escape_latex


class ResumeService:
    """Service class for generating LaTeX resumes from JSON profile data."""
    
    def __init__(self) -> None:
        """Initialize the resume service."""
        self.logger = logging.getLogger(__name__)
        self._env = self._create_jinja_environment()
    
    def _create_jinja_environment(self) -> Environment:
        """
        Create and configure the Jinja2 environment.
        
        Returns:
            Configured Jinja2 Environment instance.
            
        Raises:
            TemplateNotFoundError: If template directory doesn't exist.
        """
        if not config.TEMPLATES_DIR.exists():
            raise TemplateNotFoundError(f"Templates directory not found: {config.TEMPLATES_DIR}")
        
        env = Environment(
            loader=FileSystemLoader(str(config.TEMPLATES_DIR)),
            **config.JINJA_DELIMITERS
        )
        env.filters['escape_latex'] = escape_latex
        
        return env
    
    def _load_profile_data(self, context_path: str | Path) -> Dict[str, Any]:
        """
        Load and validate profile data from JSON file.
        
        Args:
            context_path: Path to the JSON profile file.
            
        Returns:
            Dictionary containing profile data.
            
        Raises:
            ProfileNotFoundError: If profile file doesn't exist.
            InvalidProfileDataError: If profile data is invalid.
        """
        context_path = Path(context_path)
        
        if not context_path.is_file():
            raise ProfileNotFoundError(f"Profile file not found: {context_path}")
        
        try:
            with open(context_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            
            # Basic validation - ensure required fields exist
            required_fields = ["name", "contact"]
            for field in required_fields:
                if field not in data:
                    raise InvalidProfileDataError(f"Required field '{field}' missing from profile")
            
            self.logger.info(f"Successfully loaded profile data from: {context_path}")
            return data
            
        except json.JSONDecodeError as e:
            raise InvalidProfileDataError(f"Invalid JSON in profile file: {e}")
        except Exception as e:
            raise FileOperationError(f"Error reading profile file: {e}")
    
    def _render_template(self, context: Dict[str, Any]) -> str:
        """
        Render the LaTeX template with profile data.
        
        Args:
            context: Profile data dictionary.
            
        Returns:
            Rendered LaTeX content as string.
            
        Raises:
            TemplateNotFoundError: If template file is not found.
        """
        try:
            template = self._env.get_template(config.RESUME_TEMPLATE)
            rendered = template.render(context)
            self.logger.info("Template rendered successfully")
            return rendered
            
        except TemplateNotFound:
            raise TemplateNotFoundError(f"Template not found: {config.RESUME_TEMPLATE}")
        except Exception as e:
            raise FileOperationError(f"Error rendering template: {e}")
    
    def _write_latex_file(self, content: str, output_path: Path) -> None:
        """
        Write rendered LaTeX content to file.
        
        Args:
            content: Rendered LaTeX content.
            output_path: Path where to write the .tex file.
            
        Raises:
            FileOperationError: If writing fails.
        """
        try:
            # Ensure output directory exists
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(content)
            
            self.logger.info(f"LaTeX file written to: {output_path}")
            
        except Exception as e:
            raise FileOperationError(f"Error writing LaTeX file: {e}")
    
    def _copy_class_file(self, output_dir: Path) -> None:
        """
        Copy the LaTeX class file to output directory.
        
        Args:
            output_dir: Directory where to copy the class file.
            
        Raises:
            FileOperationError: If copying fails.
        """
        try:
            cls_src = config.TEMPLATES_DIR / config.LATEX_CLASS_FILE
            cls_dst = output_dir / config.LATEX_CLASS_FILE
            
            if not cls_src.exists():
                raise TemplateNotFoundError(f"LaTeX class file not found: {cls_src}")
            
            if not cls_dst.exists():
                shutil.copy2(cls_src, cls_dst)
                self.logger.info(f"Copied class file to: {cls_dst}")
                
        except Exception as e:
            raise FileOperationError(f"Error copying class file: {e}")
    
    def _compile_pdf(self, tex_path: Path) -> Path:
        """
        Compile LaTeX file to PDF.
        
        Args:
            tex_path: Path to the .tex file.
            
        Returns:
            Path to the generated PDF file.
            
        Raises:
            LaTeXCompilationError: If compilation fails.
        """
        try:
            output_dir = tex_path.parent
            
            # Run pdflatex
            cmd = [
                *config.PDFLATEX_ARGS,
                "-output-directory", str(output_dir),
                str(tex_path)
            ]
            
            self.logger.info(f"Compiling PDF with command: {' '.join(cmd)}")
            
            # Use errors='replace' to handle encoding issues in LaTeX output
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True, 
                check=True,
                encoding='utf-8',
                errors='replace'
            )
            
            pdf_path = tex_path.with_suffix(".pdf")
            
            if not pdf_path.exists():
                raise LaTeXCompilationError("PDF file was not generated")
            
            self.logger.info(f"PDF compiled successfully: {pdf_path}")
            return pdf_path
            
        except subprocess.CalledProcessError as e:
            error_msg = f"LaTeX compilation failed: {e.stderr}"
            self.logger.error(error_msg)
            raise LaTeXCompilationError(error_msg)
        except Exception as e:
            raise LaTeXCompilationError(f"Unexpected error during compilation: {e}")
    
    def _cleanup_auxiliary_files(self, tex_path: Path) -> None:
        """
        Clean up auxiliary files generated during LaTeX compilation.
        
        Args:
            tex_path: Path to the .tex file (used to determine base name).
        """
        output_dir = tex_path.parent
        base_name = tex_path.stem
        
        # Files to clean up
        files_to_remove = [
            output_dir / f"{base_name}{ext}" 
            for ext in config.AUXILIARY_EXTENSIONS
        ]
        files_to_remove.append(output_dir / config.LATEX_CLASS_FILE)
        
        for file_path in files_to_remove:
            if file_path.exists():
                try:
                    file_path.unlink()
                    self.logger.debug(f"Removed auxiliary file: {file_path}")
                except Exception as e:
                    self.logger.warning(f"Failed to remove {file_path}: {e}")
    
    def generate_resume(
        self, 
        context_path: str | Path, 
        output_dir: str | Path, 
        compile_pdf: bool = False
    ) -> str:
        """
        Generate a LaTeX resume from JSON profile data.
        
        Args:
            context_path: Path to JSON file containing resume data.
            output_dir: Directory where outputs (.tex/.pdf) will be saved.
            compile_pdf: Whether to compile the .tex to .pdf.
            
        Returns:
            Path to the generated .tex or .pdf file.
            
        Raises:
            ProfileNotFoundError: If profile file doesn't exist.
            InvalidProfileDataError: If profile data is invalid.
            TemplateNotFoundError: If template files are missing.
            LaTeXCompilationError: If PDF compilation fails.
            FileOperationError: If file operations fail.
        """
        # Convert paths to Path objects
        context_path = Path(context_path)
        output_dir = Path(output_dir)
        
        # Load and validate profile data
        profile_data = self._load_profile_data(context_path)
        
        # Render template
        latex_content = self._render_template(profile_data)
        
        # Write LaTeX file
        tex_path = output_dir / f"{config.DEFAULT_OUTPUT_FILENAME}.tex"
        self._write_latex_file(latex_content, tex_path)
        
        # Copy class file for compilation
        self._copy_class_file(output_dir)
        
        if compile_pdf:
            # Compile to PDF
            pdf_path = self._compile_pdf(tex_path)
            
            # Clean up auxiliary files
            self._cleanup_auxiliary_files(tex_path)
            
            return str(pdf_path)
        
        return str(tex_path)
