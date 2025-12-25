# [Task]: T096
# [Spec]: specs/001-phase-ii-web-app/spec.md
# [Phase]: Hackathon II Phase II - BONUS

FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8001

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD python -c "import httpx; httpx.get('http://localhost:8001/health', timeout=5.0)"

# Run MCP server
CMD ["python", "-m", "mcp.server.fastmcp", "server:mcp", "--host", "0.0.0.0", "--port", "8001"]
