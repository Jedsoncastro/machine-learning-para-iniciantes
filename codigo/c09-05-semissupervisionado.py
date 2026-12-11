# Semissupervisionado: agrupar os 2.000 alunos (k-means do Capítulo 8) e
# perguntar o perfil de só 1 aluno por grupo. O rótulo vale para o grupo todo.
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

sorteio = random.Random(1)
_, grupo, centros = min(kmeans(pontos, 4, sorteio) for _ in range(5))

def espalhar(entrevistados):    # {grupo: aluno entrevistado} -> acertos
    rotulo = {j: a["perfil_real"] for j, a in entrevistados.items()}
    return sum(rotulo[g] == a["perfil_real"] for a, g in zip(alunos, grupo))

# Entrevista o aluno mais perto do centro de cada grupo: 4 rótulos à mão.
tipicos = {}
for j in range(4):
    membros = [i for i, g in enumerate(grupo) if g == j]
    perto = min(membros, key=lambda i: d2(pontos[i], centros[j]))
    tipicos[j] = alunos[perto]
    print(f"grupo {j} ({len(membros)} alunos): entrevistado diz",
          f"'{alunos[perto]['perfil_real']}'")
print("com 4 rótulos à mão, perfis certos:", espalhar(tipicos), "de 2000")

# E se, no grupo 0, a equipe tivesse entrevistado um aluno atípico?
atipico = next(a for a, g in zip(alunos, grupo)
               if g == 0 and a["perfil_real"] == "fim de semana")
print("com 1 entrevistado atípico no grupo 0:",
      espalhar({**tipicos, 0: atipico}), "de 2000")
