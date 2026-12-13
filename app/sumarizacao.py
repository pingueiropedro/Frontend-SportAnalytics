
import os
import pandas as pd

from dotenv import load_dotenv
from groq import Groq
from statsbombpy import sb

load_dotenv()

cliente = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# Identificar eventos principais
def identificar_eventos(id_partida):

    dados = sb.events(match_id=id_partida)

    eventos_importantes = []

    for _, linha in dados.iterrows():

        tipo = linha.get("type")
        jogador = linha.get("player")
        equipe = linha.get("team")
        minuto = linha.get("minute")
        periodo = linha.get("period")

        # Gols durante a partida e prorrogação
        if (
            tipo == "Shot"
            and linha.get("shot_outcome") == "Goal"
            and periodo != 5
        ):
            eventos_importantes.append({
                "evento": "Gol",
                "jogador": jogador,
                "equipe": equipe,
                "minuto": minuto
            })

        if periodo == 5 and tipo == "Shot":

            eventos_importantes.append({
                "evento": "Penalti",
                "jogador": jogador,
                "equipe": equipe,
                "resultado": linha.get("shot_outcome")
            })

        if linha.get("pass_goal_assist") == True:

            eventos_importantes.append({
                "evento": "Assistência",
                "jogador": jogador,
                "equipe": equipe,
                "minuto": minuto
            })

        cartao = linha.get("foul_committed_card")

        if pd.notna(cartao):

            eventos_importantes.append({
                "evento": "Cartão",
                "jogador": jogador,
                "equipe": equipe,
                "minuto": minuto,
                "tipo_cartao": str(cartao)
            })

    return eventos_importantes


def gerar_resumo(eventos, estilo="formal"):

    if not eventos:
        return "Não foram encontrados eventos importantes."

    gols = [
        evento for evento in eventos
        if evento["evento"] == "Gol"
    ]

    penaltis = [
        evento for evento in eventos
        if evento["evento"] == "Penalti"
    ]

    outros_eventos = [
        evento for evento in eventos
        if evento["evento"] not in ["Gol", "Penalti"]
    ]

    # Organizar eventos por minuto
    outros_eventos = sorted(
        outros_eventos,
        key=lambda evento: evento.get("minuto") or 0
    )

    # Calcular placar da partida
    placar = {}

    for gol in gols:

        equipe = gol["equipe"]

        placar[equipe] = placar.get(equipe, 0) + 1

    placar_texto = " x ".join(
        f"{equipe} {quantidade}"
        for equipe, quantidade in placar.items()
    )

    # Calcular gols na disputa
    placar_penaltis = {}

    for penalti in penaltis:

        if penalti["resultado"] == "Goal":

            equipe = penalti["equipe"]

            placar_penaltis[equipe] = (
                placar_penaltis.get(equipe, 0) + 1
            )

    # Escolher estilo da narração
    estilos = {
        "formal": "Use linguagem formal, como uma reportagem esportiva.",
        "engracado": "Use linguagem descontraída e bem-humorada, sem inventar acontecimentos.", # OBS: Engracado ao invés de engraçado, para suportar teclados que nao possuem o 'ç'
        "tecnico": "Use linguagem técnica, destacando o desempenho e os acontecimentos da partida."
    }

    if estilo not in estilos:
        return "Estilo inválido. Escolha: formal, engracado ou tecnico."

    contexto = {
        "placar_da_partida": placar_texto,
        "gols": gols,
        "outros_eventos": outros_eventos,
        "cobrancas_de_penaltis": penaltis,
        "gols_na_disputa": placar_penaltis
    }

    resposta = cliente.chat.completions.create(

        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "system",
                "content": f"""
                Você é um comentarista esportivo.

                Escreva um resumo da partida em português brasileiro.

                Estilo escolhido: {estilos[estilo]}

                Regras:
                - Use somente os dados fornecidos.
                - Não invente acontecimentos.
                - O placar da partida é calculado pelo Python.
                - Não misture gols da partida com gols dos pênaltis.
                - Se houver cobranças de pênaltis, mencione a disputa.
                - Não declare o vencedor dos pênaltis sem dados suficientes.
                - Respeite a ordem cronológica dos acontecimentos.
                - Seja claro.
                """
            },
            {
                "role": "user",
                "content": f"Dados da partida: {contexto}"
            }
        ],

        temperature=0.2
    )

    return resposta.choices[0].message.content


# Executar o programa
if __name__ == "__main__":

    id_partida = 3869685

    eventos = identificar_eventos(id_partida)

    print("\nEVENTOS IDENTIFICADOS:")
    print(eventos)

    resumo = gerar_resumo(eventos, estilo="tecnico")

    print("\nRESUMO DA PARTIDA:")
    print(resumo)
