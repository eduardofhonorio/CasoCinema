import sqlite3

class FilmeRepository:
    def __init__(self):
        self.db = "cinemas.db"
        self._criar_tabela()

    def _criar_tabela(self):
        with sqlite3.connect(self.db) as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS filmes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TET,
                duracao INTEGER)""")
    def salvar(self, filme_dict):
        with sqlite3.connect(self.db) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO filmes (titulo,duracao) VALUES (?, ?)", 
                (filme_dict['titulo'], filme_dict['duracao']))
            return cursor.lastrowid
    
    def listar(self):
        with sqlite3.connect(self.db) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM filmes")
            return  cursor.fetchall()
