from pydantic import BaseModel, Field

class PartidaRequest(BaseModel):

    id_partida: int = Field(
        gt=0,
        description="ID da partida na StatsBomb"
    )

    estilo: str = Field(
        default='Formal',
        description='Estilo da narração: Formal, Engracado ou tecnico'
    )

class JogadorRequest(BaseModel):

    id_partida: int = Field(
        gt=0,
        description="ID da partida na StatsBomb"
    )

    nome_jogador: str = Field(
        min_length=2,
        description="Nome ou parte do nome do jogador"
    )

class EventosRequest(BaseModel):

    id_partida: int = Field(
        gt=0,
        description="ID da partida na StatsBomb"
    )

    tipo_evento: str = Field(
        default="todos",
        description="Tipo de evento que será consultado /n" \
        "'gols, 'cartoes, 'passes, 'finalizacoes"
    )

    periodo: int = Field(
        default=3869685,
        ge=0,
        le=2,
        description="0 = partida inteira, 1 = primeiro tempo, 2 = segundo tempo"
    )

class ComparacaoRequest(BaseModel):

    id_partida: int = Field(
        default= 3869685,
        gt=0,
        description="ID da partida na StatsBomb"
    )

    jogador1: str = Field(
        default='Lionel Messi',
        min_length=2,
        description="Nome do primeiro jogador"
    )

    jogador2: str = Field(
        default='Kylian Mbappé',
        min_length=2,
        description="Nome do segundo jogador"
    )

