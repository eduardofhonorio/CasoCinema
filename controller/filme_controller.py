from service.filme_service import FilmeService

class FilmeController:
    def __init__(self):
        self.service = FilmeService()

    def criar_filme(self, titulo, duracao):
        return self.service.cadastrar(titulo, duracao)

    def listar_filmes(self):
        return self.service.listar_catalogo()