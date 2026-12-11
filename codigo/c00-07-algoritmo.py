# Um ALGORITMO é uma sequência de passos. Exemplo: quem estudou mais horas?
from trilha import turma_pequena

treino, prova = turma_pequena()

maior = treino[0]                 # passo 1: suponha que o primeiro é o maior
for aluno in treino:              # passo 2: olhe um por um
    if aluno["horas_mes"] > maior["horas_mes"]:   # passo 3: achou alguém maior?
        maior = aluno             #          então ele vira o novo "maior"
print("Feito à mão:", maior["id"], maior["horas_mes"])   # passo 4: a saída

# O Python já traz esse algoritmo pronto, na função max():
pronto = max(treino, key=lambda a: a["horas_mes"])
print("Pronto do Python:", pronto["id"], pronto["horas_mes"])
