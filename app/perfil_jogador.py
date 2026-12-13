
from statsbombpy import sb
import pandas as pd


def converter_tempo(tempo):

    if not tempo:
        return None

    minutos, segundos = tempo.split(":")

    return int(minutos) + int(segundos) / 60


def calcular_minutos_jogados(id_partida, nome_jogador, dados):
    
    lineups = sb.lineups(
        match_id=id_partida,
        fmt="dict"
    )

    jogador_encontrado = None

    for equipe in lineups.values():

        for jogador in equipe["lineup"]:

            if jogador["player_name"] == nome_jogador:
                jogador_encontrado = jogador
                break

        if jogador_encontrado:
            break

    if not jogador_encontrado:
        return None

    posicoes = jogador_encontrado.get("positions", [])

    if not posicoes:
        return 0

    entradas = [
        posicao for posicao in posicoes
        if (
            posicao.get("start_reason") == "Starting XI"
            or "Substitution - On" in str(posicao.get("start_reason"))
        )
    ]

    if not entradas:
        return None

    inicio = converter_tempo(entradas[0]["from"])

    saidas = [
        posicao for posicao in posicoes
        if "Substitution - Off" in str(posicao.get("end_reason"))
    ]

    if saidas:

        fim = converter_tempo(saidas[-1]["to"])

    else:

        eventos_partida = dados[dados["period"] != 5]

        ultimo_evento = eventos_partida.sort_values(
            by=["minute", "second"]
        ).iloc[-1]

        fim = (
            ultimo_evento["minute"]
            + ultimo_evento["second"] / 60
        )

    minutos = fim - inicio

    return round(minutos)



def gerar_perfil_jogador(id_partida, nome_jogador):

    dados = sb.events(match_id=id_partida)

    jogadores = dados["player"].dropna().unique()

    encontrados = [
         nome for nome in jogadores
    if all(
        palavra.lower() in nome.lower()
        for palavra in nome_jogador.split()
    )
]
    if not encontrados:
        return "Jogador não encontrado."

    if len(encontrados) > 1:
        return f"Mais de um jogador encontrado: {encontrados}"

    nome_exato = encontrados[0]

    jogador = dados[
        dados["player"] == nome_exato
    ]

    total_passes = len(
        jogador[jogador["type"] == "Pass"]
    )

    total_finalizacoes = len(
        jogador[jogador["type"] == "Shot"]
    )

    desarmes = jogador[
        (jogador["type"] == "Duel")
        & (jogador["duel_type"] == "Tackle")
    ]

    total_desarmes = len(desarmes)

    minutos = calcular_minutos_jogados(
        id_partida,
        nome_exato,
        dados
    )

    perfil = {
        "jogador": nome_exato,
        "passes": total_passes,
        "finalizacoes": total_finalizacoes,
        "desarmes": total_desarmes,
        "minutos_jogados": minutos
    }

    return perfil


if __name__ == "__main__":

    id_partida = 3869685

    nome = "Messi"

    resultado = gerar_perfil_jogador(
        id_partida,
        nome
    )

    print("\nPERFIL DO JOGADOR:")
    tabela = pd.DataFrame(resultado)
    print(tabela)
