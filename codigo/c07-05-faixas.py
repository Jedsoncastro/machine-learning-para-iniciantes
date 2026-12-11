# Trocar o número por uma faixa: quanto se perde?
from trilha import carregar_alunos, separar_treino_prova

treino, prova = separar_treino_prova(carregar_alunos())
treino = [a for a in treino if a["cancelou"] == 0]     # como no Capítulo 4:
prova = [a for a in prova if a["cancelou"] == 0]       # só quem ficou


def faixa(horas):
    return "até 10 h" if horas < 10 else ("10 a 25 h" if horas < 25 else "25 h ou +")


# Regressão: y = W * x, com W pelos mínimos quadrados (Capítulo 4).
W = (sum(a["horas_mes"] * a["horas_prox_mes"] for a in treino)
     / sum(a["horas_mes"] ** 2 for a in treino))
erro_reta = sum(abs(W * a["horas_mes"] - a["horas_prox_mes"])
                for a in prova) / len(prova)

# Classificação em faixas, e com um modelo PERFEITO, que nunca erra a faixa.
# Para virar horas de novo, cada faixa vira a média de horas dela no treino.
media = {}
for f in ("até 10 h", "10 a 25 h", "25 h ou +"):
    horas = [a["horas_prox_mes"] for a in treino if faixa(a["horas_prox_mes"]) == f]
    media[f] = sum(horas) / len(horas)
erro_faixa = sum(abs(media[faixa(a["horas_prox_mes"])] - a["horas_prox_mes"])
                 for a in prova) / len(prova)

print(f"Reta (W = {W:.2f}): erro médio na prova = {erro_reta:.2f} h")
print("Faixa vira horas:", {f: round(m, 1) for f, m in media.items()})
print(f"Faixa sempre certa: erro médio na prova = {erro_faixa:.2f} h")
print("10.0 h e 24.9 h caem na mesma faixa?", faixa(10.0) == faixa(24.9))
print("int(88.9) =", int(88.9), "<- o .9 não volta mais")
