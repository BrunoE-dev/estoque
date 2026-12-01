# produtos/almoxarifado.py — a classe Almoxarifado guarda os produtos de uma unidade

class Almoxarifado:

    def __init__(self, unidade):
        self.unidade = unidade
        self.produtos = []

    def adicionar(self, produto):
        self.produtos.append(produto)

    def buscar(self, codigo):
        for a in self.produtos:
            if a.codigo == codigo:
                return a
        return None

    def entrada(self, codigo, qtd):
        p = self.buscar(codigo)
        if p is None:
            return False
        p.entrada(qtd)
        return True

    def saida(self, codigo, qtd):
        p = self.buscar(codigo)
        if p is None:
            return False
        return p.saida(qtd)
    def listar(self):
        lista = []
        for p in self.produtos:
            lista.append(p.listar_produtos())
        return lista


    def solicitacao_compra(self):
        lista = []

        for p in self.produtos:
            if p.situacao() !="OK":
                lista.append({
                    "codigo": p.codigo,
                    "nome" : p.listar_produtos()["nome"],
                    "situacao":p.situacao()

                })
        return lista

    def valor_estoque(self):
        total = 0
        for p in self.produtos:
            total = total + (p.quantidade * p.preco)
        return total

    def para_dicionario(self):
        return {
            "unidade": self.unidade,
            "total_produtos": len(self.produtos),
            "produtos": self.listar()
        }
