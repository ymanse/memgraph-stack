# Graphiti MCP Server with Memgraph backend
# Deps baked in image, source mounted as volume from D:/dev_ext/graphiti/mcp_server/

FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    "graphiti-core>=0.23.1" \
    "mcp>=1.9.4" \
    "openai>=1.91.0" \
    "pydantic-settings>=2.0.0" \
    "pyyaml>=6.0" \
    "typing-extensions>=4.0.0" \
    "python-dotenv>=1.0.1" \
    "starlette>=0.27.0" \
    "httpx>=0.28.0" \
    "diskcache>=5.6.3"

WORKDIR /app/mcp

# Config baked into image (overridable via volume mount)
COPY config.yaml /app/mcp/config/config.yaml

EXPOSE 8000

# Source files (main.py, src/) mounted as volumes in docker-compose
CMD ["python", "main.py", "--config", "/app/mcp/config/config.yaml", "--transport", "sse"]
