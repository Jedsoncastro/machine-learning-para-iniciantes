# Regressão: prever as horas de estudo do mês que vem (um NÚMERO).
# Modelo: horas_prox_mes = W x horas_mes. Quanto ele erra, em média?
from trilha import carregar_alunos, amostra

alunos = carregar_alunos()
ficaram = [a for a in alunos if a["cancelou"] == 0]
# Os mesmos 14 alunos da simulação (8 do plano mensal, 6 do anual).
turma = amostra(ficaram, "plano", {"mensal": 8, "anual": 6}, semente=5)


def erro_medio(W):
    """Média da distância entre o valor real e o palpite da reta."""
    return sum(abs(a["horas_prox_mes"] - W * a["horas_mes"])
               for a in turma) / len(turma)


W = 1.0   # palpite ingênuo: "vai estudar o mesmo que estudou"
print("horas_mes  real  palpite  erro")
for a in turma[:4]:
    palpite = W * a["horas_mes"]
    erro = a["horas_prox_mes"] - palpite
    print(f"{a['horas_mes']:9.1f} {a['horas_prox_mes']:5.1f}"
          f" {palpite:8.1f} {erro:5.1f}")
print(f"W = 1.00 -> erro médio {erro_medio(1.0):.2f} h por aluno")
print(f"W = 0.40 -> erro médio {erro_medio(0.4):.2f} h por aluno")
