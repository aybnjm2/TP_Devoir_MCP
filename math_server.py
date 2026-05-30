# math_server.py
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("math-server")

@mcp.tool()
def add(a: float, b: float) -> float:
    """Additionnez deux nombres et renvoyez la somme.
    Utilisez cet outil lorsque l’utilisateur demande d’effectuer une addition.
    Args:
        a: terme 1.
        b: terme 2.
    Returns:
        somme de a et b.
    """
    return a + b

# 3. On expose le deuxième outil
@mcp.tool()
def multiply(a: float, b: float) -> float:
    """mulitiplier deux nombres et renvoyez le produit.
    Utilisez cet outil lorsque l’utilisateur demande d’effectuer une multiplication.
    Args:
        a: terme 1.
        b: terme 2.
    Returns:
        produit de a et b.
    """
    return a * b

@mcp.tool()
def divide(a: float, b: float) -> str | float:
    """Divisez le premier nombre par le second nombre.
    Utilisez cet outil lorsque l’utilisateur demande d’effectuer une division.
    Args:
        a: numerateur.
        b: denominateur.
    Returns:
        resultat de la division, ou un message d'erreur si b est 0.
    """
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b

if __name__ == "__main__":
    mcp.run(transport="stdio")
