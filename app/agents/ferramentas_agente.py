from langchain_core.tools import tool
from statsbombpy import sb
from app.perfil_jogador import gerar_perfil_jogador
import pandas as pd
import json


@tool
def consultar_eventos_partida(
    id_partida: int,
    tipo_evento: str,
    periodo: int = 0
) -> str:
    """
    Consulta eventos de uma partida.

    tipo_evento pode ser: passes, finalizacoes, gols ou cartoes.
    periodo 0 significa partida inteira.
    periodo 1 significa primeiro tempo.
    periodo 2 significa segundo tempo.
    """

    dados = sb.events(match_id=id_partida)

    if periodo in [1, 2]:
        dados = dados[dados["period"] == periodo]

    if tipo_evento == "passes":
        eventos = dados[dados["type"] == "Pass"]

    elif tipo_evento == "finalizacoes":
        eventos = dados[dados["type"] == "Shot"]

    elif tipo_evento == "gols":
        eventos = dados[
            (dados["type"] == "Shot")
            & (dados["shot_outcome"] == "Goal")
        ]

    elif tipo_evento == "cartoes":
        eventos = dados[
            dados["foul_committed_card"].notna()
        ]

    else:
        return "Tipo de evento não reconhecido."

    quantidade = eventos["player"].value_counts()

    if quantidade.empty:
        return "Nenhum evento encontrado."

    return quantidade.to_string()


@tool
def comparar_jogadores(
    id_partida: int,
    nome_jogador1: str,
    nome_jogador2: str
) -> str:
    """
    Compara as estatísticas de dois jogadores em uma partida.
    """

    jogador1 = gerar_perfil_jogador(
        id_partida,
        nome_jogador1
    )

    jogador2 = gerar_perfil_jogador(
        id_partida,
        nome_jogador2
    )

    if not isinstance(jogador1, dict):
        return str(jogador1)

    if not isinstance(jogador2, dict):
        return str(jogador2)

    resultado = {
        "jogador1": jogador1,
        "jogador2": jogador2
    }

    return json.dumps(
        resultado,
        ensure_ascii=False,
        indent=2
    )
