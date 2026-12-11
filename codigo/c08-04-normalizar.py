# O que acontece se uma coluna vier em outra unidade (minutos em vez de horas)
# e ninguém dividir pela escala? Mesmo k-means, mesmos sorteios.
import random
from trilha import carregar_alunos, PERFIS

alunos = carregar_alunos()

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

def batem(grupo):
    return sum(max(sum(1 for a, g in zip(alunos, grupo)
                       if g == j and a["perfil_real"] == p) for p in PERFIS)
               for j in set(grupo))

minutos = [a["horas_mes"] * 60 for a in alunos]
dias = [a["dias_sem_entrar"] for a in alunos]
versoes = {
    "minutos e dias, crus": list(zip(minutos, dias)),
    "minutos/3000 e dias/60": [(m / 3000, d / 60) for m, d in zip(minutos, dias)],
}
for nome, pontos in versoes.items():
    sorteio = random.Random(1)
    _, grupo, centros = min(kmeans(pontos, 4, sorteio) for _ in range(5))
    print(f"{nome}: {batem(grupo)} de 2000 no grupo da maioria do seu perfil")
    medias = []                  # centro de cada grupo, de volta em minutos e dias
    for j in range(4):
        do_grupo = [i for i, g in enumerate(grupo) if g == j]
        medias.append((round(sum(minutos[i] for i in do_grupo) / len(do_grupo)),
                       round(sum(dias[i] for i in do_grupo) / len(do_grupo), 1)))
    print("   centros (minutos, dias):", sorted(medias))
