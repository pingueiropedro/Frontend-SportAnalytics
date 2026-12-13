from statsbombpy import sb 

def buscar_partida(id_partida):
    '''
    Recebe o ID de uma partida e retorna seus
    respectivos eventos
    '''

    eventos = sb.events(match_id=id_partida)

    return eventos

if __name__ == '__main__':
    id_partida = 3869685

    dados = buscar_partida(id_partida)
    print('Quantidade de Eventos', len(dados))
    print('\nTipo de Eventos:')
    print(dados['type'].value_counts())

    print('\nPrimeiros Eventos:')
    print(dados[['type', 'player', 'team']].head(10))

def filtrar_eventos(id_partida, tipo_evento="todos", periodo=0):

    eventos = buscar_partida(id_partida)

    if periodo in [1, 2]:
        eventos = eventos[eventos["period"] == periodo]

    if tipo_evento == "gols":
        eventos = eventos[
            (eventos["type"] == "Shot")
            & (eventos["shot_outcome"] == "Goal")
        ]

    elif tipo_evento == "cartoes":
        eventos = eventos[
            eventos["foul_committed_card"].notna()
        ]

    elif tipo_evento == "passes":
        eventos = eventos[eventos["type"] == "Pass"]

    elif tipo_evento == "finalizacoes":
        eventos = eventos[eventos["type"] == "Shot"]

    return eventos
