# Três candidatos, treino com 1.600 alunos, nota na prova com 400.
from trilha import carregar_alunos, separar_treino_prova

COLUNAS = ["horas_mes", "dias_sem_entrar", "meses_assinante"]
treino, prova = separar_treino_prova(carregar_alunos())

def acuracia(prever, alunos):
    return sum(prever(a) == a["cancelou"] for a in alunos) / len(alunos)

# 1) Linha de base: não olha nada e diz sempre "ninguém cancela".
def ninguem_cancela(aluno):
    return 0

# 2) Decoreba: guarda a resposta de cada id do treino.
memoria = {a["id"]: a["cancelou"] for a in treino}
def decoreba(aluno):
    return memoria.get(aluno["id"], 0)

# 3) A melhor regra de um limite, procurada nos 1.600 do treino.
melhor = None
for coluna in COLUNAS:
    valores = sorted({a[coluna] for a in treino})
    for v1, v2 in zip(valores, valores[1:]):
        lim = (v1 + v2) / 2
        ac = acuracia(lambda a: 1 if a[coluna] > lim else 0, treino)
        if melhor is None or ac > melhor[0]:
            melhor = (ac, coluna, lim)
_, col, lim = melhor
def regra(aluno):
    return 1 if aluno[col] > lim else 0

print(f"Regra achada no treino: cancela se {col} > {lim}")
print("candidato         treino   prova")
for nome, f in (("ninguém cancela", ninguem_cancela), ("decoreba", decoreba),
                ("regra", regra)):
    print(f"{nome:<16} {acuracia(f, treino):>7.2%} {acuracia(f, prova):>7.2%}")
