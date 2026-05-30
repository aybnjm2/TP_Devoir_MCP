# dual_agent.py
import asyncio
import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.messages import HumanMessage

# Utilisation d'un modèle standard (adaptez avec ChatGoogleGenerativeAI si besoin comme à l'ex 2)
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv(override=True)

# --- ÉTAPE 3.3 : Connexion simultanée aux deux serveurs (MultiServerMCPClient) ---
client = MultiServerMCPClient({
    "hr": {
        "command": "python",
        "args": ["hr_server.py"],
        "transport": "stdio",
    },
    "notes": {
        "command": "python",
        "args": ["notes_server.py"],
        "transport": "stdio",
    }
})

# --- ÉTAPE 3.4 : Le Middleware de journalisation ---
@wrap_tool_call
def logger_middleware(request, handler):
    """Intercepte et affiche les arguments avant chaque appel d'outil."""
    tool_name = request.tool_call["name"]
    args = request.tool_call["args"]
    
    # Affichage demandé dans les critères de validation
    print(f"[MCP] tool={tool_name} args={args}")
    
    # On laisse l'exécution continuer normalement vers le serveur
    return handler(request)

# --- ÉTAPE 3.5 : Création de l'agent et test ---
async def main():
    # Récupération de tous les outils des 2 serveurs
    tools = await client.get_tools()
    
    print(f"Outils découverts ({len(tools)}) : {[t.name for t in tools]}")
    # Doit afficher : ['get_employee', 'list_employees_by_department', 'update_salary', 'add_note', 'get_notes']

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    # Injection du middleware et des outils dans l'agent
    agent = create_agent(
        model=llm,
        tools=tools,
        middleware=[logger_middleware],
        system_prompt="Tu es un assistant RH polyvalent. Utilise les outils à ta disposition."
    )

    print("\ndebut du Test")
    question = "Récupère la fiche de E003 puis ajoute la note 'Excellent trimestre' à son dossier."
    print(f"Utilisateur: {question}\n")
    
    response = await agent.ainvoke({
        "messages": [HumanMessage(question)]
    })
    
    print("\nRéponse finale de l'agent :")
    print(response["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())