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

def aprovar(quem, numero):

    pedido = _buscar_ou_404(numero)

    _conferir(pedido.aprovar(quem))

    repo.atualizar(pedido)          # novo: grava o status e o histórico no banco

    return pedido.para_dicionario()

def reprovar(quem, numero, motivo):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.reprovar(quem, motivo))
    repo.atualizar(pedido)   
    return pedido.para_dicionario()

def avancar(quem, numero):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.avancar(quem))
    repo.atualizar(pedido)   
    return pedido.para_dicionario()

def cancelar(quem, numero, motivo):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.cancelar(quem, motivo))
    repo.atualizar(pedido)   
    return pedido.para_dicionario()

def criar(quem,itens):
    if quem.surpervisor is None:
        raise recusado("Inclua pelo menos um item.")
    numero = repo.proximo+numero()
    pedio=  SolicitacaoCompra(numero, quem.unidade, quem.matricula, quem.supervisor)
    for item in itens:
        pedido.adicionar_item(item["codigo"], item["nome"], item["quantidade"])

    repo.salvar(pedido)
    return pedido.para_dicionario()


