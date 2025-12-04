def adicionar_livro():
    # Criar uma lista representando o carrinho
    carrinho = []

    while True:
        novo_livro = input("Informe qual o livro você deseja adicionar ao carrinho ou 'sair': ")
        # Caso o usuário escreva sair
        if novo_livro == 'sair':
            break

        # Lógica se o usuário digitar o nome do produto
        carrinho.append(novo_livro)
        print(f" O livro {novo_livro} foi adicionado com sucesso no carrinho. 🛒")

    # Exibir os produtos que estão no carrinho
    for livro in carrinho:
        print(livro)

adicionar_livro()