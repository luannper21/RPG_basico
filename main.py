from jogo import Jogo

def main():
    """Ponto de entrada do jogo."""
    try:
        jogo = Jogo()
        jogo.iniciar()
    except Exception as e:
        print(f"Erro fatal: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()