# O mesmo k-means nos mesmos 32 alunos, mas com outros sorteios iniciais.
# Agora, sim, abrimos o perfil escondido para conferir os grupos.
import math
from trilha import carregar_alunos, amostra

oito = {"maratonista": 8, "constante": 8, "fim de semana": 8, "sumido": 8}
alunos = amostra(carregar_alunos(), "perfil_real", oito, semente=7)
pontos = [(a["horas_mes"], a["dias_sem_entrar"]) for a in alunos]
semente = 7

def sortear():
    global semente
    semente = semente * 16807 % 2147483647
    return semente / 2147483647

def distancia(a, b):
    return math.hypot((a[0] - b[0]) / 50, (a[1] - b[1]) / 60)

def kmeans(k=4):
    escolhidos = []
    while len(escolhidos) < k:
        i = int(sortear() * len(pontos))
        if i not in escolhidos:
            escolhidos.append(i)
    centros, grupo, rodada = [pontos[i] for i in escolhidos], [-1] * 32, 0
    while True:
        rodada += 1
        novo = [min(range(k), key=lambda j: distancia(p, centros[j]))
                for p in pontos]
        if novo == grupo:
            return grupo, rodada
        grupo = novo
        for j in range(k):
            m = [p for p, g in zip(pontos, grupo) if g == j]
            if m:
                centros[j] = (sum(x[0] for x in m) / len(m),
                              sum(x[1] for x in m) / len(m))

def batem(grupo):   # quantos alunos estão no grupo da maioria do seu perfil
    total = 0
    for j in set(grupo):
        perfis = [a["perfil_real"] for a, g in zip(alunos, grupo) if g == j]
        total += max(perfis.count(p) for p in set(perfis))
    return total

# O 1º sorteio é o da simulação; os outros são os cliques em "Sortear de novo".
for vez in range(1, 7):
    grupo, rodadas = kmeans()
    tamanhos = sorted((grupo.count(j) for j in range(4)), reverse=True)
    print(f"sorteio {vez}: parou na rodada {rodadas}, grupos {tamanhos},",
          f"{batem(grupo)} de 32 batem com o perfil")
    maior = max(range(4), key=grupo.count)
    if grupo.count(maior) > 8:          # um grupo grande demais: o que juntou?
        perfis = [a["perfil_real"] for a, g in zip(alunos, grupo) if g == maior]
        print("   no grupo de", len(perfis), "estão:",
              {p: perfis.count(p) for p in sorted(set(perfis))})
