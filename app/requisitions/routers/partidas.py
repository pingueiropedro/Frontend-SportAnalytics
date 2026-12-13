
from fastapi import APIRouter, HTTPException

from app.sumarizacao import identificar_eventos, gerar_resumo
from app.requisitions.tabelas import PartidaRequest, EventosRequest
from app.api_futebol import filtrar_eventos

router = APIRouter(
    prefix='/matches',
    tags=['Partidas']
)


@router.post("/summary")
def resumo_partida(request: PartidaRequest):

    try:

        eventos = identificar_eventos(request.id_partida)

        resumo = gerar_resumo(
            eventos,
            estilo=request.estilo
            )

        return {
            "id_partida": request.id_partida,
            "resumo": resumo,
            'estilo': request.estilo
        }

    except Exception as erro:

        raise HTTPException(
            status_code=500,
            detail=str(erro)
        )

@router.post("/events")
def consultar_eventos(request: EventosRequest):

    try:

        eventos = filtrar_eventos(
            request.id_partida,
            request.tipo_evento,
            request.periodo
        )

        return {
            "id_partida": request.id_partida,
            "tipo_evento": request.tipo_evento,
            "periodo": request.periodo,
            "quantidade": len(eventos),
            "eventos": eventos[
                ["minute", "type", "player", "team"]
            ].fillna("").to_dict(orient="records")
        }

    except Exception as erro:

        raise HTTPException(
            status_code=500,
            detail=str(erro)
        )
