"""Custom entrypoint that runs mcp-memgraph with SSE transport.

mcp-memgraph's config.py only allows 'stdio' and 'streamable-http',
but the underlying FastMCP supports 'sse' natively. This entrypoint
bypasses the config enum and runs the server with SSE transport directly.
"""

import os
import logging

logging.basicConfig(level=os.getenv("MCP_LOG_LEVEL", "INFO").upper())
logger = logging.getLogger("mcp-memgraph-sse")

# Set read-only from env (default false for write operations)
os.environ.setdefault("MCP_READ_ONLY", "false")

from mcp_memgraph.servers import get_server

server_name = os.getenv("MCP_SERVER", "server").lower()
server_module = get_server(server_name)
mcp = server_module.mcp

host = os.getenv("MCP_HOST", "0.0.0.0")
port = int(os.getenv("MCP_PORT", "8000"))

logger.info("Starting mcp-memgraph SSE on %s:%d", host, port)
mcp.run(transport="sse", host=host, port=port)
