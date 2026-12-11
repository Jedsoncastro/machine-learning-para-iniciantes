# Lote x online, com a reta do Capítulo 4: horas_prox_mes = W * horas_mes.
# Depois do treino chegam alunos novos e, no meio deles, 10 linhas com um
# defeito de importação: horas_prox_mes gravado em MINUTOS (x 60).
from trilha import carregar_alunos, separar_treino_prova

treino, prova = separar_treino_prova(carregar_alunos())
ficaram = [a for a in treino if a["cancelou"] == 0]

# Em lote: mínimos quadrados (Capítulo 4) uma vez, e o W fica congelado.
W_lote = (sum(a["horas_mes"] * a["horas_prox_mes"] for a in ficaram)
          / sum(a["horas_mes"] ** 2 for a in ficaram))

novos = [(a["horas_mes"], a["horas_prox_mes"]) for a in prova
         if a["cancelou"] == 0][:40]
chegada = novos[:30] + [(x, y * 60) for x, y in novos[30:]]  # 10 com defeito

# Online: o ciclo chuta-compara-ajusta (Capítulo 4) a cada linha que chega.
W, TAXA = W_lote, 0.001
for i, (x, y) in enumerate(chegada, start=1):
    erro = y - W * x                 # chuta e compara com o gabarito
    W = W + TAXA * erro * x          # ajusta: empurra W na direção do erro
    if i in (30, 33, 36, 40):
        print(f"depois de {i:>2} linhas: W online = {W:7.3f}")

print(f"W em lote (congelado)    = {W_lote:7.3f}")
print(f"aluno com 20 h neste mês -> lote prevê {W_lote * 20:.1f} h,"
      f" online prevê {W * 20:.1f} h")
