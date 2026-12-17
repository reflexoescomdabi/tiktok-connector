
import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "TikTok Connector",
    stateless_http=True
)

@mcp.tool()
def estado_conector() -> str:
    """Verifica se o conector está ativo."""
    return "TikTok Connector está ativo!"

@mcp.tool()
def informacoes_conector() -> str:
    """Apresenta informações do conector."""
    return "Integração TikTok em desenvolvimento."

if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000))
    )
