# Mesma informação, unidade diferente: os vizinhos mudam?
import math
from trilha import carregar_alunos, amostra

antigos = amostra(carregar_alunos(), "cancelou", {1: 12, 0: 24}, semente=6)
novo = (20, 6.0)                       # 20 dias sem entrar, 6 horas de estudo


def vizinhos(escala_dias, escala_estudo, minutos=False, k=3):
    """Os k mais perto. Se minutos=True, o estudo é medido em minutos."""
    fator = 60 if minutos else 1       # 1 hora = 60 minutos
    def dist(a):
        dd = (a["dias_sem_entrar"] - novo[0]) / escala_dias
        de = (a["horas_mes"] * fator - novo[1] * fator) / escala_estudo
        return math.sqrt(dd ** 2 + de ** 2)
    perto = sorted(antigos, key=dist)[:k]
    return [(a["dias_sem_entrar"], a["horas_mes"]) for a in perto]


print("Sem normalizar, estudo em horas:  ", vizinhos(1, 1))
print("Sem normalizar, estudo em minutos:", vizinhos(1, 1, minutos=True))
print("Normalizado, estudo em horas:     ", vizinhos(60, 50))
print("Normalizado, estudo em minutos:   ", vizinhos(60, 50 * 60, minutos=True))
