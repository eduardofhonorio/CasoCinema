from repository.filme_repository import FilmeRepository

class FilmeService:
    def __init__(self):
        self.repo = FilmeRepository()

    def cadastrar(self,titulo,duracao):
        if duracao < 30:
            return "Erro: Duração muito curta."

        dados = {"titulo": titulo, "duracao": duracao}
        return self.repo.salvar(dados)

    def listar_catalogo(self):
        return self.repo.listar()