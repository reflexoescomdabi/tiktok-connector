from mcp.server.fastmcp import FastMCP

mcp = FastMCP("TikTok Connector")

@mcp.tool()
def pesquisar_tiktok(termo: str) -> str:
    """
    Pesquisa informações sobre um tema no TikTok.
    """
    return f"Pesquisa solicitada sobre: {termo}"

@mcp.tool()
def analisar_perfil(username: str) -> str:
    """
    Analisa informações públicas de um perfil TikTok.
    """
    return f"Perfil solicitado: @{username}"

if __name__ == "__main__":
    mcp.run()
