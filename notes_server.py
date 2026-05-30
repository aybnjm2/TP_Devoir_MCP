# notes_server.py
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("notes-server")

# Dictionnaire en mémoire pour stocker les notes des employés
# Format: {"E001": ["Excellente présentation", ...]}
NOTES = {}

@mcp.tool()
def add_note(employee_id: str, note: str) -> str:
    """Attache une note textuelle au dossier de l'employé."""
    if employee_id not in NOTES:
        NOTES[employee_id] = []
    NOTES[employee_id].append(note)
    return f"Note ajoutée avec succès au dossier de l'employé {employee_id}."

@mcp.tool()
def get_notes(employee_id: str) -> list[str]:
    """Retourne la liste des notes du dossier d'un employé."""
    # Retourne une liste vide si l'employé n'a pas encore de notes
    return NOTES.get(employee_id, [])

if __name__ == "__main__":
    mcp.run(transport="stdio")