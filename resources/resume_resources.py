"""Resume-related resources for the LaTeX MCP Server."""

import json
from pathlib import Path
from fastmcp import FastMCP
from config import config


def register_resources(mcp: FastMCP) -> None:
    """Register all resume-related resources with the MCP server."""
    
    @mcp.resource("profiles://list")
    def list_profiles() -> str:
        """List all available JSON profile files in storage/profile directory."""
        try:
            profiles = []
            if config.PROFILE_DIR.exists():
                for json_file in config.PROFILE_DIR.glob("*.json"):
                    profiles.append({
                        "name": json_file.stem,
                        "filename": json_file.name,
                        "relative_path": f"storage/profile/{json_file.name}",
                        "size_bytes": json_file.stat().st_size
                    })
            
            return json.dumps({
                "available_profiles": profiles,
                "count": len(profiles),
                "directory": "storage/profile",
                "usage": "Use the relative_path values in the generate_resume_tool"
            }, indent=2)
        except Exception as e:
            return json.dumps({"error": f"Failed to list profiles: {e}"})
    
    @mcp.resource("outputs://list")
    def list_outputs() -> str:
        """List all generated output files in storage/output directory."""
        try:
            outputs = []
            if config.OUTPUT_DIR.exists():
                for file_path in config.OUTPUT_DIR.iterdir():
                    if file_path.is_file():
                        outputs.append({
                            "filename": file_path.name,
                            "relative_path": f"storage/output/{file_path.name}",
                            "extension": file_path.suffix,
                            "size_bytes": file_path.stat().st_size,
                            "type": "PDF" if file_path.suffix == ".pdf" else "LaTeX" if file_path.suffix == ".tex" else "Other"
                        })
            
            return json.dumps({
                "generated_outputs": outputs,
                "count": len(outputs),
                "directory": "storage/output"
            }, indent=2)
        except Exception as e:
            return json.dumps({"error": f"Failed to list outputs: {e}"})
    
    @mcp.resource("examples://usage")
    def usage_examples() -> str:
        """Provide usage examples for the resume generation system."""
        return json.dumps({
            "resume_generation_examples": {
                "using_prompts": {
                    "description": "Use registered prompts for easier resume generation",
                    "available_prompts": [
                        "Generate Resume from Profile",
                        "Quick PDF Resume", 
                        "Quick LaTeX Resume",
                        "Resume Generation Guide"
                    ]
                },
                "direct_tool_usage": {
                    "description": "Call generate_resume_tool directly with proper paths",
                    "examples": [
                        {
                            "description": "Generate PDF resume",
                            "parameters": {
                                "context_path": "storage/profile/jagadesh_ronanki.json",
                                "output_dir": "storage/output",
                                "compile_pdf": True
                            }
                        },
                        {
                            "description": "Generate LaTeX resume only", 
                            "parameters": {
                                "context_path": "storage/profile/jagadesh_ronanki.json",
                                "output_dir": "storage/output",
                                "compile_pdf": False
                            }
                        }
                    ]
                },
                "important_notes": [
                    "Always use relative paths starting with 'storage/'",
                    "Profile files must be in storage/profile/ directory",
                    "Output files will be saved to storage/output/ directory",
                    "Use .json extension for profile files"
                ]
            }
        }, indent=2)
