import os
from Cliente import Cliente
from Filme import Filme

class Locadora:
    def __init__(self):
        self.filmes = self.carregar_filmes() #preenchendo o atributo filmes com os dados
        self.clientes = self.carregar_clientes()

    def cadastrar_filme(self, filme):
        self.filmes.append(filme) #adiciona ao fim
        self.salvar_filmes()
        print("Filme cadastrado")

    def cadastrar_cliente(self, cliente):
        if any(c.cpf == cliente.cpf for c in self.clientes): #any percorre a lista de clientes pra verfificar o cpf
            print("CPF já cadastrado")
        else:
            self.clientes.append(cliente)
            self.salvar_clientes()
            print("Cliente cadastrado")

    def listar_clientes(self):
        if self.clientes:
            for cliente in self.clientes:
                print(cliente)
        else:
            print("Não há clientes cadastrados")

    def listar_filmes_disponiveis(self):
        filmes_disponiveis = [f for f in self.filmes if f.disponivel]
        if filmes_disponiveis:
            for filme in filmes_disponiveis:
                print(filme)
        else:
            print("Não há filmes disponíveis")

    def _buscar_cliente_e_filme(self, cpf_cliente, codigo_filme):
         cliente = next((c for c in self.clientes if c.cpf == cpf_cliente), None)
         filme = next((f for f in self.filmes if f.codigo == codigo_filme), None)
         return cliente, filme


    def alugar_filme(self, cpf_cliente, codigo_filme):
        cliente, filme = self._buscar_cliente_e_filme(cpf_cliente, codigo_filme)
        if not cliente:
            print("Cliente não encontrado.")
        elif not filme:
            print("Filme não encontrado.")
        elif not filme.disponivel:
            print("O filme não está disponível para alugar.")
        else:
            filme.disponivel = False
            self.salvar_filmes()
            print("Filme alugado!")

    def devolver_filme(self, cpf_cliente, codigo_filme):
        cliente, filme = self._buscar_cliente_e_filme(cpf_cliente, codigo_filme)
        if not cliente:
            print("Cliente não encontrado.")
        elif not filme:
            print("Filme não encontrado.")
        elif filme.disponivel:
            print("Este filme não foi alugado.")
        else:
            filme.disponivel = True
            self.salvar_filmes()
            print("Filme devolvido!")

    def carregar_filmes(self):
        filmes = []
        if os.path.exists('filmes.txt'):
            with open('filmes.txt', 'r') as f:
                for linha in f:
                    dados = linha.strip().split(',')
                    codigo, titulo, genero, ano, disponivel = dados
                    filme = Filme(codigo, titulo, genero, int(ano), disponivel == 'True')
                    filmes.append(filme)
        return filmes

    def carregar_clientes(self):
        clientes = []
        if os.path.exists('clientes.txt'):
            with open('clientes.txt', 'r') as f:
                for linha in f:
                    cpf, nome = linha.strip().split(',')
                    cliente = Cliente(cpf, nome)
                    clientes.append(cliente)
        return clientes

    def salvar_filmes(self):
        with open('filmes.txt', 'w') as f:
            for filme in self.filmes:
                f.write(f"{filme.codigo},{filme.titulo},{filme.genero},{filme.ano},{filme.disponivel}\n")

    def salvar_clientes(self):
        with open('clientes.txt', 'w') as f:
            for cliente in self.clientes:
                f.write(f"{cliente.cpf},{cliente.nome}\n")