executar = True
class Livro:
    def __init__(self, titulo, autor, ano):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano

    def exibir_informacoes(self):
        print(f'Título: {self.titulo}')
        print(f'Autor: {self.autor}')
        print(f'Ano: {self.ano}')

class Biblioteca:
    def __init__(self):
        self.livros = []
        self.usuarios = {}

    def adicionar_livro(self, livro):
        self.livros.append(livro)

    def exibir_livros(self):
        for livro in self.livros:
            livro.exibir_informacoes()
            print('---')

    def obter_usuario(self, nome):
        if nome not in self.usuarios:
            self.usuarios[nome] = Usuario(nome)
        return self.usuarios[nome]

    def emprestar_livro(self, nome_usuario, titulo_livro):
        for livro in self.livros:
            if livro.titulo == titulo_livro:
                usuario = self.obter_usuario(nome_usuario)
                usuario.emprestar_livro(livro)
                self.livros.remove(livro)
                return True
        return False

    def exibir_livros_emprestados(self, nome_usuario):
        usuario = self.usuarios.get(nome_usuario)
        if usuario is None or not usuario.livros_emprestados:
            print(f'Nenhum livro emprestado para {nome_usuario}.')
            return
        usuario.exibir_livros_emprestados()

class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self.livros_emprestados = []

    def emprestar_livro(self, livro):
        self.livros_emprestados.append(livro)

    def exibir_livros_emprestados(self):
        print(f'Livros emprestados por {self.nome}:')
        for livro in self.livros_emprestados:
            livro.exibir_informacoes()
            print('---')
def continuar():
    resposta = input("Deseja continuar? (s/n): ").lower()
    if resposta == 's':
        return True
    elif resposta == 'n':
        return False
    else:   
        print("Resposta inválida. Por favor, digite 's' para sim ou 'n' para não.")
        return continuar()

biblioteca = Biblioteca()
while executar:
    menu = input("Digite 1 para adicionar um livro, 2 para exibir os livros, 3 para emprestar um livro, ou 4 para exibir os livros emprestados: ")
    if menu == "1":
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor do livro: ")
        ano = input("Digite o ano de publicação do livro: ")
        novo_livro = Livro(titulo, autor, ano)
        biblioteca.adicionar_livro(novo_livro)
        executar = continuar()
    elif menu == "2":
        biblioteca.exibir_livros()
        executar = continuar()
    elif menu == "3":
        nome_usuario = input("Digite o nome do usuário: ")
        livro_para_emprestar = input("Digite o título do livro para emprestar: ")
        if biblioteca.emprestar_livro(nome_usuario, livro_para_emprestar):
            print(f'Livro "{livro_para_emprestar}" emprestado para {nome_usuario}.')
        else:
            print(f'Livro "{livro_para_emprestar}" não encontrado na biblioteca.')
        executar = continuar()
    elif menu == "4":
        nome_usuario = input("Digite o nome do usuário: ")
        biblioteca.exibir_livros_emprestados(nome_usuario)
        executar = continuar()
    else:
        print("Opção inválida!")