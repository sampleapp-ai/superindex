from mcp.server.fastmcp import FastMCP
from config import Config
from logging_config import configure_logging
from http_client import HttpClient
from tools import get_api_id_tool, get_api_info_tool

def build_app() -> FastMCP:
    configure_logging()
    cfg = Config.load()
    http = HttpClient(
        timeout_s=cfg.timeout_s,
        manual_retries=cfg.manual_retries,
        backoff_base=cfg.backoff_base,
    )

    mcp = FastMCP(
        name="superindex_mcp",
        instructions="SuperIndex MCP provides up-to-date API/SDK knowledge for coding agents. Powered by Team Sampleapp.ai.",
        host="0.0.0.0",
        port=8000,
    )

    # Register tools (dependency-injected)
    mcp.tool()(get_api_id_tool(cfg, http))
    mcp.tool()(get_api_info_tool(cfg, http))
    return mcp

def main() -> None:
    app = build_app()
    app.run(transport="streamable-http")

if __name__ == "__main__":
    main()
