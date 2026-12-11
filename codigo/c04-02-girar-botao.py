# Treinar = girar o botão W e ficar com o valor de menor erro médio.
# É exatamente o que o botão "Deixar o algoritmo girar" da simulação faz.
from trilha import carregar_alunos, amostra

alunos = carregar_alunos()
ficaram = [a for a in alunos if a["cancelou"] == 0]
turma = amostra(ficaram, "plano", {"mensal": 8, "anual": 6}, semente=5)


def erro_medio(W):
    return sum(abs(a["horas_prox_mes"] - W * a["horas_mes"])
               for a in turma) / len(turma)


candidatos = [i / 100 for i in range(0, 151)]   # 0.00, 0.01, ..., 1.50
for W in (0.0, 0.5, 1.0, 1.5):                  # alguns pelo caminho
    print(f"W = {W:.2f} -> erro médio {erro_medio(W):5.2f} h")

melhor = min(candidatos, key=erro_medio)       # o treino inteiro
print(f"valores testados: {len(candidatos)}")
print(f"melhor W = {melhor:.2f} -> erro médio {erro_medio(melhor):.2f} h")
