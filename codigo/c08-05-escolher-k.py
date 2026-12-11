# Quantos grupos? Rodamos o k-means com k de 1 a 8 e medimos o espalhamento
# (a soma das distâncias ao quadrado de cada aluno até o centro do seu grupo).
import random
from trilha import carregar_alunos

alunos = carregar_alunos()
pontos = [(a["horas_mes"] / 50, a["dias_sem_entrar"] / 60) for a in alunos]

def d2(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

def kmeans(pontos, k, sorteio):
    centros, grupo = sorteio.sample(pontos, k), None
    while True:
        novo = [min(range(k), key=lambda j: d2(p, centros[j])) for p in pontos]
        if novo == grupo:
            break
        grupo = novo
        for j in range(k):
            m = [p for p, g in zip(pontos, grupo) if g == j] or [centros[j]]
            centros[j] = (sum(x[0] for x in m) / len(m),
                          sum(x[1] for x in m) / len(m))
    return sum(d2(p, centros[g]) for p, g in zip(pontos, grupo)), grupo, centros

anterior = None
for k in range(1, 9):
    sorteio = random.Random(1)
    esp, grupo, _ = min(kmeans(pontos, k, sorteio) for _ in range(5))
    queda = "" if anterior is None else f"  (caiu {anterior - esp:6.2f})"
    menor = min(grupo.count(j) for j in range(k))
    print(f"k = {k}: espalhamento {esp:6.2f}{queda}, menor grupo: {menor} alunos")
    anterior = esp
