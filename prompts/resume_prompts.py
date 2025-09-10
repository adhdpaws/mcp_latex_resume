"""Resume-related prompts for the LaTeX MCP Server."""

from fastmcp import FastMCP


def register_prompts(mcp: FastMCP) -> None:
    """Register all resume-related prompts with the MCP server."""
    
    @mcp.prompt(title="Generate Resume from Profile")
    def generate_resume_from_profile(profile_name: str = "jagadesh_ronanki", output_format: str = "pdf") -> str:
        """
        Generate a LaTeX resume from a JSON profile file with proper relative paths.
        
        Args:
            profile_name: Name of the profile JSON file (without .json extension)
            output_format: Output format - 'pdf' for compiled PDF, 'tex' for LaTeX only
        """
        # Ensure .json extension
        if not profile_name.endswith('.json'):
            profile_filename = f"{profile_name}.json"
        else:
            profile_filename = profile_name
        
        # Determine compile_pdf based on output format
        compile_pdf = output_format.lower() == "pdf"
        
        # Format the request with proper relative paths starting with storage/
        return f"""Please use the generate_resume_tool with these exact parameters:

context_path: storage/profile/{profile_filename}
output_dir: storage/output
compile_pdf: {compile_pdf}

This will generate a {"PDF" if compile_pdf else "LaTeX"} resume from the profile {profile_filename}."""
    
    @mcp.prompt(title="Quick PDF Resume")
    def quick_pdf_resume(profile_name: str = "jagadesh_ronanki") -> str:
        """
        Quickly generate a PDF resume with default settings.
        
        Args:
            profile_name: Name of the profile JSON file (without .json extension)
        """
        # Ensure .json extension
        if not profile_name.endswith('.json'):
            profile_filename = f"{profile_name}.json"
        else:
            profile_filename = profile_name
        
        return f"""Please use the generate_resume_tool with these exact parameters:

context_path: storage/profile/{profile_filename}
output_dir: storage/output
compile_pdf: true

This will generate a PDF resume from the profile {profile_filename}."""
    
    @mcp.prompt(title="Quick LaTeX Resume")  
    def quick_tex_resume(profile_name: str = "jagadesh_ronanki") -> str:
        """
        Quickly generate a LaTeX resume (without PDF compilation).
        
        Args:
            profile_name: Name of the profile JSON file (without .json extension)
        """
        # Ensure .json extension
        if not profile_name.endswith('.json'):
            profile_filename = f"{profile_name}.json"
        else:
            profile_filename = profile_name
        
        return f"""Please use the generate_resume_tool with these exact parameters:

context_path: storage/profile/{profile_filename}
output_dir: storage/output
compile_pdf: false

This will generate a LaTeX (.tex) resume from the profile {profile_filename}."""
    
    @mcp.prompt(title="Resume Generation Guide")
    def resume_generation_guide() -> str:
        """
        Provide guidance on using the resume generation system.
        """
        return """# LaTeX Resume Generation Guide

## Available Prompts

1. **Generate Resume from Profile** - Full control over profile and output format
2. **Quick PDF Resume** - Fast PDF generation with defaults
3. **Quick LaTeX Resume** - Fast LaTeX-only generation

## Direct Tool Usage

You can also call the generate_resume_tool directly with these parameters:

- **context_path**: Must start with `storage/profile/` followed by the JSON filename
- **output_dir**: Should be `storage/output` 
- **compile_pdf**: `true` for PDF output, `false` for LaTeX only

## Example Calls

```
generate_resume_tool(
    context_path="storage/profile/jagadesh_ronanki.json",
    output_dir="storage/output", 
    compile_pdf=true
)
```

## Available Profiles

The system looks for JSON profile files in the `storage/profile/` directory.
Common profile: `jagadesh_ronanki.json`

## Output Location

Generated files will be saved to `storage/output/`:
- LaTeX file: `resume.tex`
- PDF file: `resume.pdf` (if PDF compilation is enabled)
"""
