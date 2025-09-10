# LaTeX MCP Server

A Model Context Protocol (MCP) server that generates LaTeX resumes from JSON profile data.

## Prerequisites

When running locally (without Docker):

- Python 3.13+
- UV package manager
- LaTeX packages:
  - texlive-latex-base
  - texlive-latex-recommended
  - texlive-latex-extra
  - texlive-fonts-extra

## Installation

### Local Installation

1. Install UV package manager:
```bash
curl -fsSL https://astral.sh/uv/install.sh | sh
```

2. Install dependencies:
```bash
uv pip install -e .
```

3. Install required LaTeX packages:
```bash
sudo apt-get update
sudo apt-get install -y texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-extra
```

### Docker Installation

1. Build the Docker image:
```bash
docker build -t latex-mcp-server .
```

2. Run the Docker container:
```bash
docker run -d --name latex-mcp -p 8080:8080 -v "$(pwd)/storage:/app/storage" latex-mcp-server
```

3. Verify the container is running:
```bash
docker ps
```

4. Stop and remove the container when finished:
```bash
docker stop latex-mcp && docker rm latex-mcp
```

## Usage

### Using Prompts (Recommended)

The server includes several prompts that make it easy to generate resumes with the correct paths:

**Available Prompts:**
- **Generate Resume from Profile**: Full control over profile selection and output format
- **Quick PDF Resume**: Fast PDF generation with default settings
- **Quick LaTeX Resume**: Fast LaTeX-only generation 
- **Resume Generation Guide**: Help and usage information

**Available Resources:**
- **profiles://list**: List all available JSON profile files
- **outputs://list**: List all generated output files
- **examples://usage**: Usage examples and guidance

### Direct Tool Usage

You can also call the `generate_resume_tool` directly with these parameters:

```
context_path: storage/profile/your_profile.json
output_dir: storage/output
compile_pdf: true  # or false for LaTeX only
```

**Important:** Always use relative paths starting with `storage/` when calling the tool directly.

### Running the Server

1. Place your JSON profile in the `storage/profile/` directory.
2. Run the server:
```bash
uv run main.py
```

3. Connect to the server using any MCP client and:
   - Use the provided prompts for easy resume generation
   - Browse available profiles using `profiles://list` resource
   - Check generated outputs using `outputs://list` resource

### Example JSON Profile

See the `storage/profile/jagadesh_ronanki.json` file for an example profile structure.

## Docker Usage

When using Docker, mount volumes for the storage directory to persist data:

```bash
docker run -d --name latex-mcp -p 8080:8080 -v "$(pwd)/storage:/app/storage" latex-mcp-server
```

This command:
- `-d`: Runs the container in detached mode (background)
- `--name latex-mcp`: Names the container for easy reference
- `-p 8080:8080`: Maps port 8080 from the container to port 8080 on the host
- `-v "$(pwd)/storage:/app/storage"`: Mounts the local storage directory to the container

To check if the container is running:

```bash
docker ps
```

When you're done, stop and remove the container:

```bash
docker stop latex-mcp && docker rm latex-mcp
```

Pull image from docker registry and run

```bash
docker pull jagadeshronanki/latex-resume-renderer:latest
docker run -d --name latex-mcp-test -p 8080:8080 -v "$(pwd)/storage:/app/storage" jagadeshronanki/latex-resume-renderer:latest
```

To Start 
```bash
docker compose up -d
```

Add mcp server to client

```json
# .vscode/mcp.json
{
	"servers": {
		"resume-renderer-mcp": {
			"url": "http://0.0.0.0:8080/mcp",
			"type": "http"
		}
	},
	"inputs": []
}
```

the content should be in
```json
{
  "context_path": "profile/jagadesh_ronanki.json",
  "output_dir": "output/"
}
```

To Stop
```bash
docker compose down
```

## Project Structure

- `main.py`: Server entry point with configuration
- `config.py`: Configuration settings and constants
- `exceptions.py`: Custom exception classes
- `services/`: Business logic services
  - `resume_service.py`: Core resume generation service
- `tools/`: MCP tool implementations
  - `latex_resume.py`: Resume generation MCP tool
- `utils/`: Utility functions
  - `latex_utils.py`: LaTeX processing utilities
- `templates/`: LaTeX templates and class files
- `storage/`: Data storage directory
  - `profile/`: JSON profile data
  - `output/`: Generated resume files
