"""LaTeX Resume MCP Server main entry point."""

import os
from fastmcp import FastMCP
from tools.latex_resume import generate_resume_tool
from prompts.resume_prompts import register_prompts
from resources.resume_resources import register_resources


def create_app() -> FastMCP:
    """Create and configure the FastMCP application."""
    mcp = FastMCP("LaTeX Resume MCP Server")
    
    # Register the resume generation tool
    mcp.tool()(generate_resume_tool)
    
    # Register prompts for better user experience
    register_prompts(mcp)
    
    # Register resources for browsing profiles and outputs
    register_resources(mcp)
    
    return mcp


def main() -> None:
    """Main entry point for the MCP server."""
    app = create_app()
    
    # Configuration from environment variables with defaults
    host = os.getenv("MCP_HOST", "0.0.0.0")  # Use 0.0.0.0 for Docker compatibility
    port = int(os.getenv("MCP_PORT", "8080"))
    transport = os.getenv("MCP_TRANSPORT", "streamable-http")
    
    app.run(transport=transport, host=host, port=port)


if __name__ == "__main__":
    main()
