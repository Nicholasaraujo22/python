def exibir_catalogo(livros):  
    print("\n Catálogo de Produtos disponíveis: ")
    print("--------------------------------")
    for livro in livros:
        print(f'ID: {livro["id"]}')
        print(f'Título: {livro["titulo"]}')
        print(f'Autor: {livro["autor"]}')
        print(f'Descrição: {livro["descricao"]}')
        print(f'Preço: {livro["preco"]}')
        print("--------------------------------")

livros = [
    {"id": 1, "titulo":"O Hobbit", "autor": "J.R.R. Tolkien", "descricao":"O Hobbit é um livro de fantasia de J.R.R. Tolkien que conta a aventura de Bilbo Bolseiro, um hobbit pacato do Condado, que é convencido pelo mago Gandalf a se juntar a treze anões, liderados por Thorin Escudo-de-Carvalho, em uma jornada para recuperar seu tesouro e sua antiga morada, a Montanha Solitária, guardados pelo dragão Smaug.", "preco": 49.90 },
   
    {"id": 2, "titulo":"Dom Casmurro", "autor": "Machado de Assis", "descricao":"Dom Casmurro é um romance realista de Machado de Assis, publicado em 1899, narrado em primeira pessoa por Bento Santiago (Bentinho) que, amargurado e idoso, reconta a história de sua vida para tentar entender se sua esposa, Capitu, o traiu.", "preco": 39.90 },
   
    {"id": 3, "titulo":"1984", "autor": "George Orwell", "descricao":"1984 é um romance distópico de George Orwell que descreve um mundo totalitário na Oceania, onde o regime do Partido, liderado pelo onipresente Grande Irmão, controla todos os aspectos da vida das pessoas através da vigilância constante, manipulação da verdade e controle da linguagem.", "preco": 59.90 },
   
    {"id": 4, "titulo":"A Menina que Roubava Livros", "autor": "Markus Zusak", "descricao":"A Menina que Roubava Livros é uma garota chamada Liesel Meminger que vive na Alemanha nazista durante a Segunda Guerra Mundial. Ela encontra consolo e refúgio nas palavras, aprendendo a ler com a ajuda de seu pai adotivo e roubando livros de um incêndio, da biblioteca do prefeito e de outros lugares. A história, narrada pela própria Morte, retrata sua sobrevivência, a resistência contra a crueldade do mundo adulto através da literatura e a humanidade encontrada em seu relacionamento com um judeu escondido no porão de sua casa. ", "preco": 44.90 },
   
    {"id": 5, "titulo":"Pequeno Príncipe", "autor": "Antoine de Saint-Exupéry", "descricao":"O Pequeno Príncipe é um menino loiro e frágil, que usa uma roupa de príncipe e vem de um pequeno asteroide chamado B-612.", "preco": 29.90 }
    ]


exibir_catalogo(livros)