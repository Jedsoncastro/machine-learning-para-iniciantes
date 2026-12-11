# A tabela vira matriz X (n linhas x p colunas) e o alvo vira o vetor y.
from trilha import turma_pequena

COLUNAS = ["horas_mes", "dias_sem_entrar", "meses_assinante"]
treino, prova = turma_pequena()

# Cada aluno vira um vetor: só os números das colunas escolhidas, NA MESMA ORDEM.
X = [[aluno[c] for c in COLUNAS] for aluno in treino]
y = [aluno["cancelou"] for aluno in treino]

n, p = len(X), len(X[0])
print(f"X tem n = {n} linhas e p = {p} colunas: {COLUNAS}")
print("x_1, o vetor do primeiro aluno:", X[0], "-> y_1 =", y[0])
print("x_2:", X[1], "-> y_2 =", y[1])
print("x_3:", X[2], "-> y_3 =", y[2])
print("y inteiro:", y)
print("Valor na linha 3, coluna 2 (dias sem entrar):", X[2][1])
