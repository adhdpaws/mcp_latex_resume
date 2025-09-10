# Multi-stage build for better caching and smaller final image
FROM python:3.13-slim AS builder

# Install uv package manager
RUN pip install --no-cache-dir uv

# Set working directory
WORKDIR /app

# Copy dependency files first for better layer caching
COPY pyproject.toml uv.lock README.md ./

# Install Python dependencies
RUN uv sync --frozen --no-dev

# Production stage
FROM python:3.13-slim AS production

# Install system dependencies including LaTeX packages and uv
RUN apt-get update && apt-get install -y --no-install-recommends \
    texlive-latex-base \
    texlive-latex-recommended \
    texlive-latex-extra \
    texlive-fonts-extra \
    curl \
    tini \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir uv

# Create non-root user for security
RUN groupadd -r mcpuser && useradd -r -g mcpuser mcpuser

# Set working directory
WORKDIR /app

# Copy Python environment from builder stage
COPY --from=builder /app/.venv /app/.venv

# Add .venv to PATH
ENV PATH="/app/.venv/bin:$PATH"

# Copy application code
COPY --chown=mcpuser:mcpuser . .

# Create necessary directories and set permissions
RUN mkdir -p /app/storage/output /app/storage/profile \
    && chown -R mcpuser:mcpuser /app/storage

# Set environment variables
# Ensure the virtual environment is in PATH
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    MCP_HOST=0.0.0.0 \
    MCP_PORT=8080 \
    MCP_TRANSPORT=streamable-http \
    PYTHONDONTWRITEBYTECODE=1

# Switch to non-root user
USER mcpuser

# Expose the port for the MCP server
EXPOSE 8080

# Add health check - simple TCP connection check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8080/mcp || exit 1

# Use tini as init system for proper signal handling
ENTRYPOINT ["tini", "--"]

# Run the MCP server using uv
CMD ["uv", "run", "-m", "main"]
