Bruno Emanoel de Andrade dos Santos
Turma desenvolvimento de sistemas noturno
o projeto faz um almoxarifado dando comandos de retirada e listas de produtos
como rodar o teste python -m testes.teste_almoxarifado.
Sistema de controle de estoque com cadastro de usuários, permissões por cargos e solicitações de compra, disponível por meio de uma API REST.
Pasta	Conteúdo
produtos/	Classes de Produto e Almoxarifado, regras de estoque, repositório, serviço e rotas da API
usuarios/	Classe Usuario, cargos e permissões, controle de acesso com login e token, serviço e rotas de autenticação
solicitacoes/	Classe de Solicitação de Compra com fluxo de aprovação e acompanhamento de status
api/	Configuração da API, tratamento de erros e identificação do usuário logado
testes/	Scripts de teste automatizados para cada módulo
# Instalar as dependências
pip install -r requirements.txt

# Subir a API
python -m uvicorn main:app --reload

# Acessar no navegador: http://localhost:8000/docs

# Rodar os testes
python -m testes.teste_api

