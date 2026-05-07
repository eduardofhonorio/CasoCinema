from controller.filme_controller import FilmeController

def main():
    ctrl = FilmeController()

    print("Cadastrando filme...")
    ctrl.criar_filme("Mad Max",169)

    print ("Filmes em Cartaz:")
    for f in ctrl.listar_filmes():
        print(f"ID: {f[0]} | Título: {f[1]} | {f[2]} min")

if __name__ == "__main__":
    main()