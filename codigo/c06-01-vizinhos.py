# KNN à mão: os 36 alunos da simulação votam sobre um aluno novo.
import math
from trilha import carregar_alunos, amostra

# Os mesmos 36 alunos do gráfico da simulação (12 cancelaram, 24 ficaram).
antigos = amostra(carregar_alunos(), "cancelou", {1: 12, 0: 24}, semente=6)
novo = {"dias_sem_entrar": 20, "horas_mes": 6.0}   # o losango do gráfico


def distancia(a, b):
    # Cada coluna é dividida pelo tamanho do seu eixo (60 dias, 50 horas).
    dd = (a["dias_sem_entrar"] - b["dias_sem_entrar"]) / 60
    dh = (a["horas_mes"] - b["horas_mes"]) / 50
    return math.sqrt(dd ** 2 + dh ** 2)


ordem = sorted(antigos, key=lambda a: distancia(a, novo))
print("Os 5 vizinhos mais perto do aluno novo (20 dias, 6 h):")
for a in ordem[:5]:
    voto = "cancelou" if a["cancelou"] else "ficou"
    print(f"  {a['dias_sem_entrar']:2} dias, {a['horas_mes']:4} h"
          f"  distância {distancia(a, novo):.3f}  -> {voto}")

for k in (1, 3, 5):
    votos = sum(a["cancelou"] for a in ordem[:k])     # quantos cancelaram
    palpite = "cancela" if votos > k / 2 else "fica"
    print(f"k = {k}: {votos} de {k} cancelaram -> palpite: {palpite}")
