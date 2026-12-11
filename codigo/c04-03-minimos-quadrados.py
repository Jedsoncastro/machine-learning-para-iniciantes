# Mínimos quadrados: uma fórmula acha o W direto, sem testar valores.
# Para a reta y = W x, a fórmula é  W = soma(x * y) / soma(x * x).
from trilha import carregar_alunos, amostra

alunos = carregar_alunos()
ficaram = [a for a in alunos if a["cancelou"] == 0]
turma = amostra(ficaram, "plano", {"mensal": 8, "anual": 6}, semente=5)
xs = [a["horas_mes"] for a in turma]
ys = [a["horas_prox_mes"] for a in turma]

W_formula = sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)


def erro_medio(W):            # média do erro sem sinal (como na simulação)
    return sum(abs(y - W * x) for x, y in zip(xs, ys)) / len(xs)


def erro_quadratico(W):       # média do erro AO QUADRADO
    return sum((y - W * x) ** 2 for x, y in zip(xs, ys)) / len(xs)


print(f"W pela fórmula = {W_formula:.3f}")
for nome, W in (("fórmula", W_formula), ("botão", 0.90)):
    print(f"{nome:8} W = {W:.3f}: erro médio {erro_medio(W):.3f} h,"
          f" erro quadrático médio {erro_quadratico(W):.3f}")
