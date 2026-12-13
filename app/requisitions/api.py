from fastapi import FastAPI, HTTPException
from app.requisitions.routers import jogadores, partidas

app = FastAPI(
    title='Api - Análise de Futebol',
    description='Análise de partidas e jogadores',
    version='1.0.0'
)

app.include_router(partidas.router)
app.include_router(jogadores.router)

@app.get("/")
def inicio():

    return {
        "mensagem": "API de Análise de Futebol funcionando!"
    }