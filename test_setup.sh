#!/bin/bash
# Test script for LaTeX MCP Server

echo "🚀 Testing LaTeX MCP Server..."
echo ""

# Check if Docker container is running
echo "📦 Checking Docker container status..."
if docker ps | grep -q "latex_mcp_server-latex-mcp-1"; then
    echo "✅ Docker container is running"
    CONTAINER_STATUS="running"
else
    echo "❌ Docker container is not running"
    CONTAINER_STATUS="stopped"
fi
echo ""

# Test Docker endpoint if container is running
if [ "$CONTAINER_STATUS" = "running" ]; then
    echo "🔗 Testing Docker MCP endpoint..."
    if curl -s http://127.0.0.1:8080/mcp/ > /dev/null 2>&1; then
        echo "✅ Docker MCP endpoint is accessible at http://127.0.0.1:8080/mcp/"
    else
        echo "❌ Docker MCP endpoint is not accessible"
    fi
fi
echo ""

# Show current MCP configuration
echo "⚙️  Current MCP configuration (.vscode/mcp.json):"
if [ -f ".vscode/mcp.json" ]; then
    cat .vscode/mcp.json
else
    echo "❌ No MCP configuration found"
fi
echo ""

# Show generated files
echo "📁 Generated resume files:"
if [ -d "storage/output" ]; then
    ls -la storage/output/
else
    echo "❌ No output directory found"
fi
echo ""

echo "🎯 Summary:"
echo "   - Docker container: $CONTAINER_STATUS"
echo "   - MCP endpoint: http://127.0.0.1:8080/mcp/"
echo "   - Resume files: storage/output/"
echo ""
echo "💡 To start Docker: docker compose up -d --remove-orphans"
echo "💡 To stop Docker: docker compose down"
