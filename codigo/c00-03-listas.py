# Lista: valores em ORDEM.  Dicionário: valores com NOME.
from trilha import carregar_alunos, turma_pequena

horas = [1.1, 26.8, 0.0, 15.0]   # horas_mes dos 4 primeiros alunos do treino
print(horas[0])                  # a primeira posição é a 0, não a 1
print(horas[3])                  # a quarta posição é a 3
print(len(horas))                # len = quantos itens a lista tem

aluno = {                        # um aluno da Trilha como dicionário
    "id": 1141,
    "plano": "mensal",
    "horas_mes": 26.8,
    "dias_sem_entrar": 3,
    "cancelou": 0,
}
print(aluno["plano"])            # busca o valor pela chave

# A turma é uma LISTA de dicionários: cada dicionário é um aluno (uma linha)
treino, prova = turma_pequena()
print("Alunos no treino:", len(treino))
print("Colunas de cada aluno:", len(treino[0]))
print("Primeiro aluno:", treino[0]["id"], treino[0]["plano"])
print("Alunos na base inteira:", len(carregar_alunos()))
