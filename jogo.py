from models.personagem import Personagem, Guerreiro, Mago, Arqueiro, Arauto, MestreBarricada, Rastreador
from models.missao import Missao
from models.item import Consumivel, Equipamento
from models.historia import Historia
from models.cidade import Cidade
from models.dungeon import Dungeon
from utils.repositorio import Repositorio
from utils.dados import DADOS_ITENS, CIDADES, DUNGEONS, INIMIGOS_ESPECIAIS, EVENTOS_ALEATORIOS
from utils.logger import Logger
import random


class Jogo:
    """Classe orquestradora do jogo."""

    def __init__(self):
        self.personagem: Personagem = None
        self.repositorio = Repositorio()
        self.logger = Logger()
        self.estado_jogo = {"personagem": None, "ouro_acumulado": 0}
        self.historia: Historia = None
        self.cidades = {nome: Cidade(**dados) for nome, dados in CIDADES.items()}
        self.cidade_atual: Cidade = self.cidades["Eldoria"]
        self.dungeons = {nome: Dungeon(**dados) for nome, dados in DUNGEONS.items()}
        self.debug = False

    def iniciar(self):
        """Loop principal."""
        while True:
            self.exibir_menu_principal()
            opcao = input("Escolha uma opção: ").strip()
            try:
                if opcao == "1":
                    self.criar_personagem()
                elif opcao == "2" and self.personagem:
                    self.iniciar_missao()
                elif opcao == "3" and self.personagem:
                    self.exibir_status()
                elif opcao == "4" and self.personagem:
                    self.salvar_jogo()
                elif opcao == "5" and self.personagem:
                    self.visitar_loja()
                elif opcao == "6" and self.personagem:
                    self.usar_item()
                elif opcao == "7":
                    self.carregar_jogo()
                elif opcao == "8" and self.personagem:
                    self.ver_historia()
                elif opcao == "9" and self.personagem:
                    self.viajar_cidade()
                elif opcao == "10" and self.personagem:
                    self.entrar_dungeon()
                elif opcao == "11" and self.personagem:
                    self.iniciar_missao_narrativa()
                elif opcao == "12":
                    print("Saindo...")
                    break
                elif opcao == "debug":
                    self.debug = not self.debug
                    print(f"Debug {'ativado' if self.debug else 'desativado'}.")
                else:
                    print("Opção inválida.")
            except Exception as e:
                print(f"Erro: {e}")
                if self.debug:
                    import traceback
                    traceback.print_exc()

    def exibir_menu_principal(self):
        print("\n=== RPG OO Avançado ===")
        print("1. Criar Personagem")
        print("2. Iniciar Missão")
        print("3. Ver Status Detalhado")
        print("4. Salvar Jogo")
        print("5. Visitar Loja")
        print("6. Usar Item")
        print("7. Carregar Jogo")
        print("8. Ver História")
        print("9. Viajar para Outra Cidade")
        print("10. Entrar em Dungeon")
        print("11. Iniciar Missão Narrativa")
        print("12. Sair")

    def criar_personagem(self):
        nome = input("Nome: ").strip()
        if not nome:
            print("Nome inválido.")
            return
        classe = input("Classe (Guerreiro/Mago/Arqueiro/Arauto/MestreBarricada/Rastreador): ").strip().lower()
        if classe == "guerreiro":
            self.personagem = Guerreiro(nome)
        elif classe == "mago":
            self.personagem = Mago(nome)
        elif classe == "arqueiro":
            self.personagem = Arqueiro(nome)
        elif classe == "arauto":
            self.personagem = Arauto(nome)
        elif classe == "mestrebarricada":
            self.personagem = MestreBarricada(nome)
        elif classe == "rastreador":
            self.personagem = Rastreador(nome)
        else:
            print("Classe inválida.")
            return
        dificuldade = input("Dificuldade (facil/medio/dificil): ").strip().lower()
        if dificuldade in ["facil", "medio", "dificil"]:
            self.personagem.dificuldade = dificuldade
        else:
            self.personagem.dificuldade = "medio"
        self.historia = Historia(classe)
        self.estado_jogo["personagem"] = self.personagem
        print(f"Personagem {nome} criado!")
        iniciar = input("Deseja começar a história de seu aventureiro agora? (s/n): ").strip().lower()
        if iniciar == "s":
            self.iniciar_historia()

    def iniciar_historia(self):
        if not self.historia:
            print("Crie um personagem primeiro.")
            return
        print(self.historia.narrar_introducao())
        input("Pressione Enter para continuar...")
        missao_inicial = self.historia.obter_missao_inicial()
        print(f"Uma {missao_inicial['nome']} aparece! Prepare-se para batalha.")
        missao = Missao(self.personagem, missao_inicial, self.logger)
        missao.executar()
        if self.personagem.hp > 0:
            self.historia.avancar_capitulo(f"Derrotou {missao_inicial['nome']}")
            ouro = random.randint(10, 20)
            self.personagem.ouro += ouro
            print(f"Você completou a introdução! Ganhou {ouro} ouro. Agora explore o mundo.")
        else:
            print("Você falhou na introdução. Tente novamente criando um novo personagem.")

    def iniciar_missao(self):
        inimigo_data = self.cidade_atual.obter_missao_aleatoria()
        if inimigo_data:
            missao = Missao(self.personagem, inimigo_data, self.logger)
            missao.executar()
            if self.personagem.hp > 0:
                self.historia.avancar_capitulo(f"Derrotou {inimigo_data['nome']}")
                ouro = random.randint(10, 50)
                self.personagem.ouro += ouro
                print(f"Ganhou {ouro} ouro!")
        else:
            print("Nenhuma missão.")

    def exibir_status(self):
        print(f"\nStatus de {self.personagem.nome} (Cidade: {self.cidade_atual.nome}):")
        print(f"Nível: {self.personagem.nivel}, XP: {self.personagem.xp}, Ouro: {self.personagem.ouro}")
        print(
            f"HP: {self.personagem.hp}/{self.personagem.hp_max}, Mana: {self.personagem.mana}/{self.personagem.mana_max}")
        print(
            f"Ataque: {self.personagem.ataque}, Defesa: {self.personagem.defesa}, Velocidade: {self.personagem.velocidade}")
        print(
            f"Chance Crítico: {self.personagem.chance_critico * 100}%, Pontos de Loucura: {self.personagem.pontos_loucura}")

    def salvar_jogo(self):
        self.estado_jogo["personagem"] = self.personagem
        self.repositorio.salvar_jogo(self.estado_jogo)
        print("Salvo!")

    def visitar_loja(self):
        itens = self.cidade_atual.listar_itens_loja() or DADOS_ITENS
        print("Itens:")
        for i, item in enumerate(itens):
            print(f"{i + 1}. {item['nome']} - {item['preco']} ouro")
        opcao = input("Comprar (c) ou Vender (v)? ").strip().lower()
        if opcao == "c":
            try:
                idx = int(input("Número: ")) - 1
                if 0 <= idx < len(itens) and self.personagem.ouro >= itens[idx]["preco"]:
                    item_data = itens[idx]
                    item = Consumivel(**item_data) if item_data["tipo"] == "consumivel" else Equipamento(**item_data)
                    self.personagem.inventario.append(item)
                    self.personagem.ouro -= item.preco
                    print(f"Comprado: {item.nome}")
                else:
                    print("Compra inválida.")
            except ValueError:
                print("Entrada inválida.")
        elif opcao == "v":
            if not self.personagem.inventario:
                print("Inventário vazio.")
                return
            for i, item in enumerate(self.personagem.inventario):
                print(f"{i + 1}. {item.nome} - {item.preco // 2} ouro")
            try:
                idx = int(input("Número: ")) - 1
                if 0 <= idx < len(self.personagem.inventario):
                    item = self.personagem.inventario.pop(idx)
                    self.personagem.ouro += item.preco // 2
                    print(f"Vendido: {item.nome}")
            except ValueError:
                print("Entrada inválida.")

    def usar_item(self):
        if not self.personagem.inventario:
            print("Inventário vazio.")
            return
        for i, item in enumerate(self.personagem.inventario):
            tipo = "Consumível" if isinstance(item, Consumivel) else "Equipamento"
            print(f"{i + 1}. {item.nome} ({tipo})")
        try:
            idx = int(input("Número: ")) - 1
            if 0 <= idx < len(self.personagem.inventario):
                item = self.personagem.inventario[idx]
                if isinstance(item, Consumivel):
                    if item.usar(self.personagem):
                        self.personagem.inventario.pop(idx)
                elif isinstance(item, Equipamento):
                    item.equipar(self.personagem)
        except ValueError:
            print("Entrada inválida.")

    def carregar_jogo(self):
        estado = self.repositorio.carregar_jogo()
        if estado:
            self.estado_jogo = estado
            self.personagem = estado["personagem"]
            print("Carregado!")
        else:
            print("Nenhum save.")

    def ver_historia(self):
        if self.historia:
            print(self.historia.obter_historia_atual())
        else:
            print("Nenhuma história.")

    def viajar_cidade(self):
        print("Cidades:")
        for nome, cidade in self.cidades.items():
            print(f"- {nome}: {cidade.descricao}")
        escolha = input("Nome da cidade: ").strip()
        if escolha in self.cidades:
            self.cidade_atual = self.cidades[escolha]
            print(f"Viajou para {escolha}!")
        else:
            print("Cidade inválida.")

    def entrar_dungeon(self):
        print("Dungeons Disponíveis:")
        for nome, dungeon in self.dungeons.items():
            print(f"- {nome}: {dungeon.descricao}")
        escolha = input("Nome da dungeon: ").strip()
        if escolha in self.dungeons:
            sucesso = self.dungeons[escolha].executar(self.personagem, self.logger)
            if sucesso:
                self.historia.avancar_capitulo(f"Completou {escolha}")
        else:
            print("Dungeon inválida.")

    def iniciar_missao_narrativa(self):
        """Missão narrativa: O Portão Perdido."""
        print("--- Aventura: O Portão Perdido ---")
        print(
            "Você está em Emberfall. Um contato oferece um artefato valioso em troca de resgatar um membro da Vigília das Mãos Quebradas nas Catacumbas dos Preservadores.")

        # Escolha moral
        escolha = input("Mentir para a Vigília e ficar com o Fragmento (1) ou entregá-lo por recompensa (2)? ").strip()
        if escolha == "1":
            print("Você mente e fica com o Fragmento! +1 Fragmento de Lâmpada.")
            self.historia.coletar_fragmento()
        else:
            print("Você entrega o Fragmento. +50 Ouro.")
            self.personagem.ouro += 50

        # Perigos
        print("Descendo nas Catacumbas...")
        if random.random() < 0.5:  # Armadilha
            print("Armadilha de lâminas! Teste de Destreza (simulado).")
            if random.random() < 0.6:  # 60% sucesso
                print("Desarmada!")
            else:
                self.personagem.hp -= 10
                print("Falhou! -10 HP.")

        # Encontro com inimigos
        inimigos = random.sample(INIMIGOS_ESPECIAIS, 2)  # 2 inimigos aleatórios
        for inimigo_data in inimigos:
            missao = Missao(self.personagem, inimigo_data, self.logger)
            missao.executar()
            if self.personagem.hp <= 0:
                print("Você falhou na aventura!")
                return

        # Chefe
        missao_chefe = Missao(self.personagem,
                              {"nome": "O Eco do Ciúme", "hp": 150, "ataque": 15, "defesa": 10, "tipo_ataque": "Mágico",
                               "vulnerabilidades": ["Físico"], "resistencias": ["Fogo"]}, self.logger)
        missao_chefe.executar()
        if self.personagem.hp > 0:
            print("Você derrotou O Eco do Ciúme! Drop: Elmo do Preservador.")
            elmo = Equipamento("Elmo do Preservador", 250, 4, 6, "critico")
            self.personagem.inventario.append(elmo)
            self.historia.avancar_capitulo("Completou O Portão Perdido")
            print("Aventura completada! História avançou.")
        else:
            print("Você falhou contra o chefe!")