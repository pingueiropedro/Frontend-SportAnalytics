from app.agents.ferramentas_agente import (
    consultar_eventos_partida,
    comparar_jogadores
)

from langchain_groq import ChatGroq
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

modelo = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

ferramentas = [
    consultar_eventos_partida,
    comparar_jogadores
]

agente = create_agent(
    model=modelo,
    tools=ferramentas,
    system_prompt="""
    Você é um assistente especializado em análise de futebol.

    Utilize as ferramentas disponíveis para consultar os dados
    das partidas e comparar jogadores.

    Responda em português, de forma simples e objetiva.

    Não invente estatísticas ou acontecimentos.
    Utilize somente os dados retornados pelas ferramentas.
    
    Responda perguntas relacionadas somente a futebol e os dados da partida.
    
    Para perguntas fora do assunto, diga: 'Não posso te responder isso, apenas estatisticas
    futebolisticas.

    """
)

print("Agente ReAct criado com sucesso!")

if __name__ == "__main__":

    print("\n⚽ AGENTE DE ANÁLISE DE FUTEBOL")
    print("Digite 'sair' para encerrar.\n")

    while True:

        pergunta = input("Você: ")

        if pergunta.lower() == "sair":
            print("Agente encerrado.")
            break

        resposta = agente.invoke({
            "messages": [
                {"role": "user", "content": pergunta}
            ]
        })

        
for mensagem in resposta["messages"]:

    if mensagem.type == "ai" and mensagem.tool_calls:

        for ferramenta in mensagem.tool_calls:
            print(
                f"\nFerramenta utilizada: {ferramenta['name']}"
            )

print("\nAgente:", resposta["messages"][-1].content)
print()

