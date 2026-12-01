# api/erros.py — respostas de erro padronizadas da API
from fastapi import HTTPException, status


def nao_encontrado(detalhe: str = "Não encontrado."):
    return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=detalhe)


def proibido(detalhe: str = "Você não tem permissão para fazer isso."):
    return HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=detalhe)


def recusado(detalhe: str = "Operação recusada."):
    return HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=detalhe)


def credencial_invalida():
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Matrícula ou senha inválida."
    )
