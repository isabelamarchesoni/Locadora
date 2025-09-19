class Cliente:
    nome: str
    cpf: int
 
    def __init__(self, cpf, nome):
        self.cpf = cpf
        self.nome = nome

    def __str__(self):
        return f"Nome: {self.nome}, CPF: {self.cpf}"