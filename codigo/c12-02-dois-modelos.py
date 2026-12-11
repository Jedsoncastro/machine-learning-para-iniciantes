# Projeto Trilha, etapas 4 e 5 (solução de referência): treinar dois
# modelos em Python puro, só com o treino, e compará-los na prova.
from trilha import carregar_alunos, separar_treino_prova

PERDIDO, ALARME = 4, 1
treino, prova = separar_treino_prova(carregar_alunos())


def custo(linhas, avisar):
    return sum(PERDIDO if a["cancelou"] and not avisar(a) else
               ALARME if not a["cancelou"] and avisar(a) else 0
               for a in linhas)


# Modelo A: regra de um limite (Caps. 1 e 3), escolhida pelo menor custo.
dias = sorted({a["dias_sem_entrar"] for a in treino})
limites = [(dias[i] + dias[i + 1]) / 2 for i in range(len(dias) - 1)]
L = min(limites, key=lambda x: custo(treino, lambda a: a["dias_sem_entrar"] > x))


def modelo_a(aluno):
    return aluno["dias_sem_entrar"] > L


# Modelo B: tabela de chances por grupo (contar porcentagens, Cap. 6).
def grupo(a):
    d = a["dias_sem_entrar"]
    return a["plano"], "0-7" if d <= 7 else "8-20" if d <= 20 else (
        "21-40" if d <= 40 else "41+")


contagem = {}
for a in treino:
    n, c = contagem.get(grupo(a), (0, 0))
    contagem[grupo(a)] = (n + 1, c + a["cancelou"])
# Para cada grupo: avisar custa 1 por aluno que fica; não avisar custa 4
# por aluno que sai. O modelo avisa os grupos em que avisar sai mais barato.
avisados = {g for g, (n, c) in contagem.items() if (n - c) * ALARME < c * PERDIDO}


def modelo_b(aluno):
    return grupo(aluno) in avisados


print(f"A aprendeu: dias_sem_entrar > {L}")
print("B aprendeu: avisar", sorted(avisados))
cancelaram = sum(a["cancelou"] for a in prova)
print("modelo  achados  falsos  precisão  recall  custo na prova")
for nome, m in (("A", modelo_a), ("B", modelo_b)):
    achados = sum(a["cancelou"] and m(a) for a in prova)
    falsos = sum(not a["cancelou"] and m(a) for a in prova)
    print(f"{nome:<8}{achados:>7}{falsos:>8}{achados / (achados + falsos):>10.0%}"
          f"{achados / cancelaram:>8.0%}{custo(prova, m):>10}")
