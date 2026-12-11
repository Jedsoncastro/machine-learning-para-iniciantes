# k-means nos 2.000 alunos da Trilha, com horas e dias divididos pela escala.
# Roda 5 sorteios e fica com o de menor "espalhamento" (veja o texto).
import random
from trilha import carregar_alunos, PERFIS

alunos = carregar_alunos()
pontos = [(a["horas_mes"] / 50, a["dias_sem_entrar"] / 60) for a in alunos]

def d2(a, b):                          # distância ao quadrado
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
    espalhamento = sum(d2(p, centros[g]) for p, g in zip(pontos, grupo))
    return espalhamento, grupo, centros

sorteio = random.Random(1)
esp, grupo, centros = min(kmeans(pontos, 4, sorteio) for _ in range(5))

print("grupo  centro (h, dias) |", " | ".join(f"{p:>13}" for p in PERFIS))
for j, (h, d) in enumerate(centros):
    perfis = [a["perfil_real"] for a, g in zip(alunos, grupo) if g == j]
    contas = " | ".join(f"{perfis.count(p):>13}" for p in PERFIS)
    print(f"  {j}    ({h * 50:4.1f}, {d * 60:4.1f})    | {contas}")
batem = sum(max(sum(1 for a, g in zip(alunos, grupo)
                    if g == j and a["perfil_real"] == p) for p in PERFIS)
            for j in range(4))
print(f"no grupo da maioria do seu perfil: {batem} de {len(alunos)}",
      f"({batem / len(alunos):.1%})")
