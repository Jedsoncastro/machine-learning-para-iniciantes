# O modelo é uma função: entra o vetor x de um aluno, sai o palpite y-chapéu.
from trilha import turma_pequena

COLUNAS = ["horas_mes", "dias_sem_entrar", "meses_assinante"]

def f(x):
    # A regra aprendida no Capítulo 1: dias_sem_entrar (posição 1) > 14.5.
    return 1 if x[1] > 14.5 else 0

treino, prova = turma_pequena()
print("aluno  x = [horas, dias, meses]    y  y_chapeu")
certos = 0
for aluno in prova:
    x = [aluno[c] for c in COLUNAS]
    y = aluno["cancelou"]
    y_chapeu = f(x)
    certos += (y == y_chapeu)
    marca = "" if y == y_chapeu else "  <- errou"
    print(f"{aluno['id']:>5}  {str(x):<26} {y}  {y_chapeu}{marca}")
print(f"Acertos: {certos} de {len(prova)}")
