class Filme:
    def __init__(self, codigo, titulo, genero, ano, disponivel=True):
        self.codigo = codigo
        self.titulo = titulo
        self.genero = genero
        self.ano = int(ano)
        self.disponivel = disponivel

    def __str__(self):
        return f"{self.codigo} - {self.titulo} ({self.ano}) - {self.genero} - Disponível: {self.disponivel}"
