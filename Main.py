from Cliente import Cliente
from Locadora import Locadora
from Filme import Filme

def exibir_menu():
    locadora = Locadora()

    while True:
        print("Menu de Opções:")
        print("1. Cadastrar Cliente")
        print("2. Cadastrar Filme")
        print("3. Listar Clientes")
        print("4. Listar Filmes Disponíveis")
        print("5. Alugar Filme")
        print("6. Devolver Filme")
        print("0. Sair")

        escolha = input("Escolha: ")

        if escolha == "1":
            cpf = input("Digite o CPF do cliente: ")
            nome = input("Digite o nome do cliente: ")
            cliente = Cliente(cpf, nome)
            locadora.cadastrar_cliente(cliente)

        elif escolha == "2":
            titulo = input("Título do filme: ")
            genero = input("Gênero do filme: ")
            ano = int(input("Ano de lançamento: "))
            codigo = input("Código do filme: ")
            filme = Filme(codigo, titulo, genero, ano)
            locadora.cadastrar_filme(filme)

        elif escolha == "3":
            locadora.listar_clientes()

        elif escolha == "4":
            locadora.listar_filmes_disponiveis()

        elif escolha == "5":
            cpf_cliente = input("Digite o CPF do cliente: ")
            codigo_filme = input("Digite o Código do filme: ")
            locadora.alugar_filme(cpf_cliente, codigo_filme)

        elif escolha == "6":
            cpf_cliente = input("Digite o CPF do cliente: ")
            codigo_filme = input("Digite o Código do filme: ")
            locadora.devolver_filme(cpf_cliente, codigo_filme)

        elif escolha == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    exibir_menu()
