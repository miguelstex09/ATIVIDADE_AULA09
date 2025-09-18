class Livro:

   def __init__(self, titulo, autor, genero, quantidade):

       self.titulo = titulo
       self.autor = autor
       self.genero = genero
       self.quantidade = quantidade

   def __str__(self):

       return f"Título: {self.titulo}, Autor: {self.autor}, Gênero: {self.genero}, Quantidade: {self.quantidade}"

#Passo 2: Criar a lista de livros

#Inicialize uma lista vazia para armazenar os livros que serão cadastrados.

livros = []

#Passo 3: Implementar funções para gerenciar os livros

#Função para cadastrar um novo livro

def cadastrar_livro():

   titulo = input("Digite o título do livro: ")
   autor = input("Digite o autor do livro: ")
   genero = input("Digite o gênero do livro: ")
   quantidade = int(input("Digite a quantidade disponível: "))

   livro = Livro(titulo, autor, genero, quantidade)

   livros.append(livro)

   print(f"Livro '{titulo}' cadastrado com sucesso!")

#Função para listar todos os livros

def listar_livros():

   if not livros:

       print("Nenhum livro cadastrado.")

   else:

       for livro in livros:

           print(livro)

#Função para buscar um livro pelo título

def buscar_livro(titulo_busca):

   for livro in livros:

       if livro.titulo.lower() == titulo_busca.lower():

           print(livro)

           return

   print(f"Livro '{titulo_busca}' não encontrado.")

#Passo 4: Utilizar a biblioteca Matplotlib para gerar um gráfico

#Primeiro, certifique-se de que a biblioteca Matplotlib está instalada. Você pode instalá-la usando pip:

#Gerar o gráfico de quantidade de livros por gênero

import matplotlib.pyplot as plt

def gerar_grafico_generos():

   if not livros:

       print("Nenhum livro cadastrado para gerar gráfico.")

       return

   generos = {}

   for livro in livros:

       generos[livro.genero] = generos.get(livro.genero, 0) + livro.quantidade

   # Gerar gráfico de barras

   plt.bar(generos.keys(), generos.values())
   plt.xlabel('Gêneros')
   plt.ylabel('Quantidade de Livros')
   plt.title('Quantidade de Livros por Gênero')
   plt.show()

#Passo 5: Testar o sistema

#Agora, podemos testar o sistema criando, listando e buscando livros, bem como gerando o gráfico:

def menu():

   while True:

       print("\nMenu:")
       print("1. Cadastrar Livro")
       print("2. Listar Livros")
       print("3. Buscar Livro pelo Título")
       print("4. Gerar Gráfico de Livros por Gênero")
       print("5. Sair")

       opcao = input("Escolha uma opção: ")

       if opcao == '1':

             cadastrar_livro()

       elif opcao == '2':

           listar_livros()

       elif opcao == '3':

           titulo = input("Digite o título do livro que deseja buscar: ")

           buscar_livro(titulo)

       elif opcao == '4':

           gerar_grafico_generos()

       elif opcao == '5':

           print("Saindo do sistema...")

           break

       else:

           print("Opção inválida. Tente novamente.")

# Executar o menu

menu()