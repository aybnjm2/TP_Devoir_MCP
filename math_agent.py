# math_agent.py
import asyncio
import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.messages import HumanMessage

# ÉTAPE 2.2 : Configuration du LLM pour Google AI Studio
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(override=True)

# 1. On déclare le serveur MCP à contacter (transport stdio)
client = MultiServerMCPClient({
    "math": {
        "command": "python",
        "args": ["math_server.py"], # Assurez-vous que le chemin est correct
        "transport": "stdio",
    }
})

async def main():
    # 2. Récupération asynchrone des outils exposés
    tools = await client.get_tools()
    
    # 3. Affichage des outils découverts
    print(f"Outils decouverts ({len(tools)}) : {[t.name for t in tools]}")
    
    # Configuration du modèle Google AI Studio
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash", 
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )
    
    # 4. Création de l'agent avec la fonction vue au Chapitre 5
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="Tu es un assistant mathématique. Utilise tes outils pour calculer."
    )
    
    # 5. Tests et exécution (avec ainvoke)
    print("\n--- Test Principal : Calcule (17 + 23) x 4 ---")
    response = await agent.ainvoke({
        "messages": [HumanMessage("Calcule (17 + 23) x 4")]
    })
    print("\nRéponse finale de l'agent :")
    print(response["messages"][-1].content)

    # --- TEST DU BONUS (Étape 2.4) ---
    print("\n--- Bonus 1 : Division normale ---")
    resp_div = await agent.ainvoke({
        "messages": [HumanMessage("Divise 10 par 2")]
    })
    print(resp_div["messages"][-1].content)

    print("\n--- Bonus 2 : Division par zéro ---")
    resp_div_zero = await agent.ainvoke({
        "messages": [HumanMessage("Divise 10 par 0")]
    })
    print(resp_div_zero["messages"][-1].content)

if __name__ == "__main__":
    # En dehors de Jupyter, asyncio.run() est obligatoire pour exécuter l'API async
    asyncio.run(main())