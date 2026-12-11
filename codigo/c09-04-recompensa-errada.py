# O mesmo labirinto, treinado duas vezes. Na segunda, a recompensa mede a
# coisa errada: cada passo vale +1 ("tempo de uso"), e a saída só +5.
import random

MAPA = ["...B.S", ".B....", "...B.B", "I....."]
MOVER = {"cima": (-1, 0), "baixo": (1, 0), "esquerda": (0, -1), "direita": (0, 1)}

def treinar(valor_passo, valor_saida, partidas=300):
    Q, sorteio = {}, random.Random(1)

    def ambiente(lugar, mov):
        lin = min(3, max(0, lugar[0] + MOVER[mov][0]))
        col = min(5, max(0, lugar[1] + MOVER[mov][1]))
        casa = MAPA[lin][col]
        if casa == "S":
            return (lin, col), valor_saida, True
        if casa == "B":
            return (lin, col), -20, True
        return (lin, col), valor_passo, False

    def partida(explorar):
        lugar, passos, acabou = (3, 0), 0, False
        while not acabou and passos < 50:
            if sorteio.random() < explorar:
                mov = sorteio.choice(list(MOVER))
            else:
                mov = max(MOVER, key=lambda m: Q.get((lugar, m), 0))
            novo, r, acabou = ambiente(lugar, mov)
            futuro = 0 if acabou else max(Q.get((novo, m), 0) for m in MOVER)
            antes = Q.get((lugar, mov), 0)
            Q[(lugar, mov)] = antes + 0.5 * (r + 0.9 * futuro - antes)
            lugar, passos = novo, passos + 1
        return passos, MAPA[lugar[0]][lugar[1]]

    for _ in range(partidas):
        partida(0.2)
    return partida(0.0)                  # o que ele faz depois de treinado

FIM = {"S": "chegou à saída", "B": "caiu no buraco", ".": "nunca saiu"}
for nome, passo, saida in [("certa ", -1, 20), ("errada", +1, 5)]:
    passos, onde = treinar(passo, saida)
    print(f"recompensa {nome} (passo {passo:+}, saída {saida:+}):",
          f"{passos} passos, {FIM[onde]}")
