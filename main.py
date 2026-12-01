# main.py — ponto de entrada da API
from fastapi import FastAPI
from usuarios.rotas import router as auth
from produtos.rotas import router as produtos
from solicitacoes.rotas import router as pedidos

app = FastAPI(title="Almoxarifado API")

app.include_router(auth)
app.include_router(produtos)
app.include_router(pedidos)


@app.get("/saude")
def saude():
    return {"status": "ok"}
