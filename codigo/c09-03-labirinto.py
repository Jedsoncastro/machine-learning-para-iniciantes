# Aprendizado por reforço (Q-learning) num labirinto INVENTADO.
# Regras: cada passo vale -1; chegar à saída vale +20; cair num buraco vale
# -20 e acaba a partida. Ninguém diz ao agente qual é o caminho certo.
import random

MAPA = ["...B.S",    # S = saída
        ".B....",    # B = buraco
        "...B.B",
        "I.....",]   # I = início
MOVER = {"cima": (-1, 0), "baixo": (1, 0), "esquerda": (0, -1), "direita": (0, 1)}
Q = {}               # a "memória" do agente: nota de cada (lugar, movimento)

def ambiente(lugar, mov):                 # devolve: novo lugar, recompensa, acabou?
    lin = min(len(MAPA) - 1, max(0, lugar[0] + MOVER[mov][0]))
    col = min(len(MAPA[0]) - 1, max(0, lugar[1] + MOVER[mov][1]))
    casa = MAPA[lin][col]
    if casa == "S":
        return (lin, col), 20, True
    if casa == "B":
        return (lin, col), -20, True
    return (lin, col), -1, False

def partida(explorar, sorteio):
    lugar, pontos, passos, acabou = (3, 0), 0, 0, False
    while not acabou and passos < 50:
        if sorteio.random() < explorar:                    # tenta algo novo
            mov = sorteio.choice(list(MOVER))
        else:                                              # usa o que sabe
            mov = max(MOVER, key=lambda m: Q.get((lugar, m), 0))
        novo, recompensa, acabou = ambiente(lugar, mov)
        futuro = 0 if acabou else max(Q.get((novo, m), 0) for m in MOVER)
        antes = Q.get((lugar, mov), 0)                     # ajusta a nota
        Q[(lugar, mov)] = antes + 0.5 * (recompensa + 0.9 * futuro - antes)
        lugar, pontos, passos = novo, pontos + recompensa, passos + 1
    return passos, pontos, MAPA[lugar[0]][lugar[1]]

sorteio = random.Random(1)
FIM = {"S": "saída", "B": "buraco", ".": "parou no meio"}
saidas = 0
for n in range(1, 301):                   # 300 partidas de treino
    passos, pontos, onde = partida(0.2, sorteio)   # 1 passo em 5 é novidade
    saidas += onde == "S"
    if n <= 2:
        print(f"partida {n}: {passos} passos, {pontos} pontos, {FIM[onde]}")
    if n % 100 == 0:
        print(f"partidas {n - 99:3} a {n}: chegou à saída em {saidas} de 100")
        saidas = 0
passos, pontos, onde = partida(0.0, sorteio)
print(f"sem explorar, no fim: {passos} passos, {pontos} pontos, {FIM[onde]}")
print("notas aprendidas:", len(Q), "pares (lugar, movimento)")
