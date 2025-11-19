# RPG OO Avançado

Um RPG textual em Python com POO avançada, combate tático, persistência JSON, cidades, histórias dinâmicas e economia.

## Pré-requisitos
- Python 3.8+.

## Como Executar
1. Execute `python main.py`.
2. Siga os menus: crie personagem, viaje, lute, salve.

## Funcionalidades
- POO: Herança, polimorfismo, encapsulamento.
- Combate: Ataque, defesa, esquiva (com probabilidades), habilidades especiais.
- Cidades: Viaje entre Eldoria, Thalor, Rivendell com missões/lojas específicas.
- Histórias: Narrativas dinâmicas por classe.
- Persistência: Salve/carregue estado completo.
- Economia: Ouro, itens consumíveis/equipamentos.

## Estrutura
- `main.py`: Entrada.
- `jogo.py`: Orquestrador.
- `models/`: Classes de entidades.
- `utils/`: Persistência, logger, dados.