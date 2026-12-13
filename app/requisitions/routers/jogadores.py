from fastapi import APIRouter, HTTPException

from app.perfil_jogador import gerar_perfil_jogador
from app.requisitions.tabelas import JogadorRequest, ComparacaoRequest



router = APIRouter(
    prefix="/players",
    tags=["Jogadores"]
)


@router.post("/profile")
def perfil_jogador(request: JogadorRequest):

    try:

        perfil = gerar_perfil_jogador(
            request.id_partida,
            request.nome_jogador
        )

        if not isinstance(perfil, dict):

            raise HTTPException(
                status_code=404,
                detail=str(perfil)
            )

        return perfil

    except HTTPException:
        raise

    except Exception as erro:

        raise HTTPException(
            status_code=500,
            detail=str(erro)
        )


@router.post("/compare")
def comparar_jogadores_api(request: ComparacaoRequest):

    try:

        jogador1 = gerar_perfil_jogador(
            request.id_partida,
            request.jogador1
        )

        jogador2 = gerar_perfil_jogador(
            request.id_partida,
            request.jogador2
        )

        if not isinstance(jogador1, dict):
            raise HTTPException(status_code=404, detail=str(jogador1))

        if not isinstance(jogador2, dict):
            raise HTTPException(status_code=404, detail=str(jogador2))

        return {
            "jogador1": jogador1,
            "jogador2": jogador2
        }

    except HTTPException:
        raise

    except Exception as erro:
        raise HTTPException(
            status_code=500,
            detail=str(erro)
        )
