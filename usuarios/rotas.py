# usuarios/rotas.py — login e dados do usuário logado
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from api.deps import UsuarioAtual
from api.erros import credencial_invalida
from usuarios.controle_acesso import ControleAcesso

router = APIRouter(prefix="/auth", tags=["Autenticação"])
acesso = ControleAcesso()


class LoginEntrada(BaseModel):
    matricula: str
    senha: str


@router.post("/login")
def login(dados: LoginEntrada):
    token = acesso.entrar(dados.matricula, dados.senha)
    if token is None:
        raise credencial_invalida()
    return {"token": token}


@router.get("/eu")
def eu(quem: UsuarioAtual):
    return quem.para_dicionario()
