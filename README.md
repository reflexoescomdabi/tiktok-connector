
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
    """Apresenta informações sobre o conector."""
    return (
        "Conector TikTok para Claude. "
        "A integração oficial com o TikTok "
        "ainda está em configuração."
    )

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
