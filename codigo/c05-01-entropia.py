# Entropia: quanto um grupo está "bagunçado" entre cancelou e ficou.
# 0 = todos iguais (arrumado); 1 = metade e metade (bagunça máxima).
import math
from trilha import carregar_alunos, turma_pequena


def entropia(cancelaram, total):
    if total == 0:
        return 0.0
    p = cancelaram / total            # fração que cancelou
    if p in (0, 1):
        return 0.0                    # grupo puro: nada a descobrir
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


alunos = carregar_alunos()
treino, _ = turma_pequena()
c_base = sum(a["cancelou"] for a in alunos)
c_turma = sum(a["cancelou"] for a in treino)

print(f"8 cancelam em 16 (metade):     {entropia(8, 16):.2f}")
print(f"0 cancelam em 16 (ninguém):    {entropia(0, 16):.2f}")
print(f"turma pequena: {c_turma} em {len(treino)}:      "
      f"{entropia(c_turma, len(treino)):.2f}")
print(f"base inteira: {c_base} em {len(alunos)}:  "
      f"{entropia(c_base, len(alunos)):.2f}")
