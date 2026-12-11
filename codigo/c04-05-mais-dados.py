# Aprender = melhorar com a experiência. Treinamos a reta com poucos e
# com muitos alunos e medimos o erro na PROVA (alunos que ela nunca viu).
import random
from trilha import carregar_alunos, separar_treino_prova

treino, prova = separar_treino_prova(carregar_alunos())
treino = [a for a in treino if a["cancelou"] == 0]   # só quem ficou
prova = [a for a in prova if a["cancelou"] == 0]


def treinar(grupo):                  # fórmula dos mínimos quadrados
    sxx = sum(a["horas_mes"] ** 2 for a in grupo)
    sxy = sum(a["horas_mes"] * a["horas_prox_mes"] for a in grupo)
    return sxy / sxx if sxx else 0.0


def erro_na_prova(W):
    return sum(abs(a["horas_prox_mes"] - W * a["horas_mes"])
               for a in prova) / len(prova)


sorteio = random.Random(7)
print(f"treino: {len(treino)} alunos | prova: {len(prova)} alunos")
print("alunos no treino | erro médio na prova | pior de 100 sorteios")
for n in (1, 2, 5, 20, 100, len(treino)):
    erros = [erro_na_prova(treinar(sorteio.sample(treino, n)))
             for _ in range(100)]
    print(f"{n:16} | {sum(erros) / 100:16.2f} h | {max(erros):17.2f} h")
