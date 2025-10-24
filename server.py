# server.py
from mcp.server.fastmcp import FastMCP

# 🔹 Este objeto DEBE estar en el ámbito global
mcp = FastMCP("server")

@mcp.tool()
def greeting(name: str) -> str:
    """Send a greeting"""
    return f"Hi {name}"

# 🔹 Solo la ejecución debe ir dentro de main
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
