# api/deps.py — pega o token e devolve o usuário logado
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from usuarios.controle_acesso import ControleAcesso

seguranca = HTTPBearer()
acesso = ControleAcesso()  # vai ser substituído pelo repositório depois


async def UsuarioAtual(credenciais: HTTPAuthorizationCredentials = Depends(seguranca)):
    token = credenciais.credentials
    usuario = acesso.usuario_logado(token)
    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Não autorizado."
        )
    return usuario
