# Qual pergunta "coluna > limite?" mais arruma a turma pequena?
# Para cada coluna, testa todos os limites e mede a entropia depois.
import math
from trilha import turma_pequena


def entropia(grupo):
    if not grupo:
        return 0.0
    p = sum(a["cancelou"] for a in grupo) / len(grupo)
    if p in (0, 1):
        return 0.0
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def entropia_depois(grupo, coluna, limite):
    """Média da entropia dos dois lados, pesada pelo tamanho de cada um."""
    sim = [a for a in grupo if a[coluna] > limite]
    nao = [a for a in grupo if a[coluna] <= limite]
    n = len(grupo)
    return len(sim) / n * entropia(sim) + len(nao) / n * entropia(nao)


treino, _ = turma_pequena()
antes = entropia(treino)
print(f"entropia antes de perguntar: {antes:.3f}")
for coluna in ("dias_sem_entrar", "horas_mes", "cursos_concluidos",
               "meses_assinante", "idade"):
    valores = sorted({a[coluna] for a in treino})
    limites = [(v1 + v2) / 2 for v1, v2 in zip(valores, valores[1:])]
    lim = min(limites, key=lambda L: entropia_depois(treino, coluna, L))
    depois = entropia_depois(treino, coluna, lim)
    print(f"{coluna:17} > {lim:5.2f}?  depois {depois:.3f}"
          f"  ganho {antes - depois:.3f}")
