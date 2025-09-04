arquivo = open("./arquivo.txt")

class Livro:
    def __init__(self, titulo, autor, editora):
        self.titulo = titulo
        self.autor = autor
        self.editora = editora

    def __str__(self):
        return f"{self.titulo},{self.autor},{self.editora}"

livros = [] 

with open ("arquivo.txt") as arquivo:
    for linha in arquivo:
        titulo, autor, editora = linha.strip().split(',')
        livro = Livro(titulo, autor, editora)
        livros.append(livro)
    
def pergunta(mensagem):
    while True:
            resposta = str(input(mensagem))

            if resposta and "," not in resposta:
                return resposta
            
def verificar(mensagem):
    while True:
        titulo = str(input(mensagem))
        cont = 0

        for livro in livros:
            if livro.titulo == titulo:
                cont += 1

        if cont == 1:
            return titulo  

while True:
    print ("""
    1 - Adicionar livro
    2 - Listar livros
    3 - Editar livro
    4 - Excluir livro
    5 - Sair """)

    while True:
        try:
            menu = int(input("Opção: "))

            if menu <= 0 or menu > 6:
                print("Digite um valor válido!")
                continue

            break
        except ValueError: 
            print("Digite um valor válido!")

    if menu == 1:
        novoTitulo = pergunta("Título do livro: ")
        novoAutor = pergunta("Nome do(a) autor(a): ")
        novaEditora = pergunta("Editora do livro: ")
        novoLivro = Livro(novoTitulo, novoAutor, novaEditora)
        livros.append(novoLivro) 

    elif menu == 2:
        for livro in livros:
            print(f"\nLivro: {livro.titulo} \nAutor: {livro.autor} \nEditora: {livro.editora} \n")

    elif menu == 3:
        titulo = verificar("Título do livro que deseja editar: ")

        print("""---Menu Editar---
1 - Editar título
2 - Editar autor
3 - Editar editora""")
        
        try:
            menuEditar = int(input("Opção: "))
        except ValueError: 
            print("Digite um valor válido!")
        
        for livro in livros:
            if livro.titulo == titulo:
                if menuEditar == 1: 
                    novoTitulo = pergunta("Novo título: ")
                    livro.titulo = novoTitulo
                    
                elif menuEditar == 2:
                    novoAutor = pergunta("Novo autor(a): ")
                    livro.autor = novoAutor

                elif menuEditar == 3:
                    novaEditora = pergunta("Nova editora: ")
                    livro.editora = novaEditora

    elif menu == 4:
         titulo = verificar("Titulo do livro que deseja excluir: ")

         for livro in livros:
             if livro.titulo == titulo:
                 livros.remove(livro)
                 
    elif menu == 5:
        break

with open ("arquivo.txt", "w") as arquivo:  
    for livro in livros:
        arquivo.write(str(livro) + "\n") 