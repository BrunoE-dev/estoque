# usuario.py — a classe Usuario: quem é a pessoa e o que ela pode fazer
# A senha nunca fica guardada como foi digitada: guardamos só o resumo (hash).

import hashlib
import secrets
from usuarios.papeis import PERMISSOES


class Usuario:
    # Construtor: matrícula, nome, senha e a lista de papéis
    def __init__(self, matricula, nome, senha, papeis, supervisor=None):
        self.matricula = matricula
        self.nome = nome
        self.papeis = papeis          # ex.: ["solicitante", "supervisor"]
        self.supervisor = supervisor  # matrícula de quem aprova os pedidos dele
        self.situacao = "ativo"       # pendente, ativo, recusado ou inativo

        # O _ na frente avisa: atributo interno, ninguém de fora mexe
        self._sal = secrets.token_hex(8)
        self._senha_hash = self._resumir(senha)

    # Transforma a senha em um resumo que não dá para desfazer
    def _resumir(self, senha):
        texto = (self._sal + senha).encode("utf-8")
        return hashlib.sha256(texto).hexdigest()

    # True se a senha digitada bate com a guardada
    def conferir_senha(self, senha):
        return self._resumir(senha) == self._senha_hash

    # True se a pessoa tem esse papel
    def tem_papel(self, papel):
        return papel in self.papeis

    # 1. Devolve True se a pessoa tem a permissão E está ativa
    def pode(self, permissao):
        if self.situacao != "ativo":
            return False
        for papel in self.papeis:
            if permissao in PERMISSOES[papel]:
                return True
        return False

    # 2. Lista de permissões sem repetição
    def permissoes(self):
        resultado = []
        for papel in self.papeis:
            for perm in PERMISSOES[papel]:
                if perm not in resultado:
                    resultado.append(perm)
        return resultado

    # 3. Troca senha apenas se a atual estiver correta
    def trocar_senha(self, atual, nova):
        if self.conferir_senha(atual):
            self._senha_hash = self._resumir(nova)
            return True
        return False

    # 4. Converte os dados para dicionário (SEM senha!)
    def para_dicionario(self):
        return {
            "matricula": self.matricula,
            "nome": self.nome,
            "papeis": self.papeis,
            "permissoes": self.permissoes(),
            "supervisor": self.supervisor,
            "situacao": self.situacao
        }
