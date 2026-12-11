# k-means passo a passo: achar 4 grupos de alunos SEM gabarito.
# São os mesmos 32 alunos e o mesmo sorteio inicial da simulação.
import math
from trilha import carregar_alunos, amostra

oito = {"maratonista": 8, "constante": 8, "fim de semana": 8, "sumido": 8}
alunos = amostra(carregar_alunos(), "perfil_real", oito, semente=7)
pontos = [(a["horas_mes"], a["dias_sem_entrar"]) for a in alunos]

def distancia(a, b):          # cada coluna dividida pela sua escala
    return math.hypot((a[0] - b[0]) / 50, (a[1] - b[1]) / 60)

semente = 7                   # o mesmo sorteador da simulação
def sortear():
    global semente
    semente = semente * 16807 % 2147483647
    return semente / 2147483647

escolhidos = []               # 1. sorteia 4 alunos para serem centros
while len(escolhidos) < 4:
    i = int(sortear() * len(pontos))
    if i not in escolhidos:
        escolhidos.append(i)
centros = [pontos[i] for i in escolhidos]
grupo = [-1] * len(pontos)    # -1 = ainda sem grupo
print("centros sorteados:", centros)

rodada = 0
while True:                   # 4. repete até ninguém trocar de grupo
    rodada += 1
    trocas = 0
    for i, p in enumerate(pontos):            # 2. vai para o mais perto
        perto = min(range(4), key=lambda j: distancia(p, centros[j]))
        if perto != grupo[i]:
            grupo[i], trocas = perto, trocas + 1
    print(f"rodada {rodada}: trocas de grupo = {trocas}")
    if trocas == 0:
        break
    for j in range(4):                        # 3. centro vai para o meio
        membros = [p for p, g in zip(pontos, grupo) if g == j]
        if membros:
            centros[j] = (sum(m[0] for m in membros) / len(membros),
                          sum(m[1] for m in membros) / len(membros))

for j, (h, d) in enumerate(centros):
    print(f"grupo {j}: {grupo.count(j)} alunos, centro em",
          f"{h:4.1f} h de estudo e {d:4.1f} dias sem entrar")
