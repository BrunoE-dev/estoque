# produtos/servico.py — as regras de produtos e estoque
from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo


def listar(quem):
    # Qualquer pessoa logada vê o estoque
    if not quem.pode("ver_produtos"):
        raise proibido()
    return repo.almoxarifado().listar()


def entrada(quem, codigo, qtd):
    # Confere permissão
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    # Confere quantidade
    if qtd <= 0:
        raise recusado("A quantidade precisa ser maior que zero.")
    # Busca o almoxarifado e faz a entrada
    almox = repo.almoxarifado()
    sucesso = almox.entrada(codigo, qtd)
    if not sucesso:
        raise nao_encontrado("Produto não encontrado.")
    # Devolve os dados atualizados do produto
    return almox.buscar(codigo).listar_produto()


def saida(quem, codigo, qtd):
    # Confere permissão
    if not quem.pode("movimentar_estoque"):
        raise proibido("Só o almoxarifado movimenta o estoque.")
    # Busca o produto
    produto = repo.buscar(codigo)
    if produto is None:
        raise nao_encontrado("Produto não encontrado.")
    # Confere saldo e faz a saída
    if not produto.saida(qtd):
        raise recusado(f"Saldo insuficiente: há {produto.quantidade} em estoque.")
    # Devolve os dados atualizados
    return produto.listar_produto()
