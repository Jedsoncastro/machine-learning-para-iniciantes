# Rótulo errado: um defeito no aplicativo de celular fez quem cancelou
# por ele ficar gravado como "ficou" (cancelou = 0). O algoritmo é o
# mesmo do Capítulo 1; só o gabarito do treino mudou.
from trilha import carregar_alunos, turma_pequena

treino, prova8 = turma_pequena()
usados = {a["id"] for a in treino + prova8}
outros = [a for a in carregar_alunos() if a["id"] not in usados]


def treinar(linhas):
    """Acha o limite de dias_sem_entrar que menos erra nas linhas."""
    dias = sorted({a["dias_sem_entrar"] for a in linhas})
    limites = [(dias[i] + dias[i + 1]) / 2 for i in range(len(dias) - 1)]
    return min(limites, key=lambda L: sum(
        (a["dias_sem_entrar"] > L) != bool(a["cancelou"]) for a in linhas))


def com_defeito(aluno):
    copia = dict(aluno)                     # não estraga o original
    if copia["dispositivo"] == "celular":
        copia["cancelou"] = 0               # o bug: cancelamento sumiu
    return copia


treino_ruim = [com_defeito(a) for a in treino]
print("cancelados no treino: certo =", sum(a["cancelou"] for a in treino),
      "| com defeito =", sum(a["cancelou"] for a in treino_ruim))
total = sum(a["cancelou"] for a in outros)
for nome, linhas in (("gabarito certo", treino), ("gabarito errado", treino_ruim)):
    L = treinar(linhas)
    certos8 = sum((a["dias_sem_entrar"] > L) == bool(a["cancelou"])
                  for a in prova8)
    achados = sum(a["cancelou"] for a in outros if a["dias_sem_entrar"] > L)
    print(f"{nome}: aprende dias_sem_entrar > {L}")
    print(f"   prova de 8: {certos8} certos | nos outros {len(outros)} alunos:"
          f" acha {achados} dos {total} que cancelaram")
