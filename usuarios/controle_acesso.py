# controle_acesso.py — a classe ControleAcesso guarda os usuários e cuida do login
# É a mesma ideia da Almoxarifado: uma classe que guarda uma lista de objetos.

import secrets
from usuarios.papeis import papeis_validos

# A mesma mensagem para matrícula que não existe e senha errada:
# se fossem diferentes, daria para descobrir quais matrículas existem.
CREDENCIAL_INVALIDA = "Matrícula ou senha inválida."


class ControleAcesso:
    # Construtor: começa sem usuários e sem ninguém logado
    def __init__(self):
        self.usuarios = []
        self.sessoes = {}  # token → matrícula de quem está logado

    # Devolve o Usuario com essa matrícula, ou None
    def buscar(self, matricula):
        for u in self.usuarios:
            if u.matricula == matricula:
                return u
        return None

    # Guarda um usuário novo; False se a matrícula já existe
    def cadastrar(self, usuario):
        achado = self.buscar(usuario.matricula)
        if achado is not None:
            return False
        self.usuarios.append(usuario)
        return True

    # 1. Faz login: devolve o token se der certo, senão None
    def entrar(self, matricula, senha):
        usuario = self.buscar(matricula)
        if usuario is None:
            return None
        if not usuario.conferir_senha(senha):
            return None
        if usuario.situacao != "ativo":
            return None
        
        token = secrets.token_hex(16)
        self.sessoes[token] = matricula
        return token

    # 2. Devolve o Usuario logado com esse token, ou None
    def usuario_logado(self, token):
        matricula = self.sessoes.get(token)
        if matricula is None:
            return None
        return self.buscar(matricula)

    # 3. Encerra a sessão; True se o token existia
    def sair(self, token):
        if token in self.sessoes:
            del self.sessoes[token]
            return True
        return False

    # 4. Altera os cargos de um usuário; None = sucesso, str = motivo do erro
    def mudar_papeis(self, quem, matricula, papeis):
        # Verifica se quem tem permissão
        if not quem.pode("mudar_papeis"):
            return "Você não tem permissão para mudar papéis."
        
        # Verifica se o usuário alvo existe
        alvo = self.buscar(matricula)
        if alvo is None:
            return "Usuário não encontrado."
        
        # Verifica se veio pelo menos um papel
        if not papeis:
            return "Escolha pelo menos um papel."
        
        # Verifica se todos os papéis são válidos
        validos = papeis_validos()
        for papel in papeis:
            if papel not in validos:
                return f"Papel inválido: {papel}"
        
        # Tudo certo — altera os papéis
        alvo.papeis = papeis
        return None
