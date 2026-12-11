# Laço for: repetir o mesmo trabalho para cada aluno da turma.
from trilha import turma_pequena

def em_risco(aluno):     # a mesma regra de c00-05, em uma linha só
    return aluno["dias_sem_entrar"] > 30 and aluno["plano"] == "mensal"

treino, prova = turma_pequena()

marcados = 0             # contadores começam em zero, ANTES do laço
cancelaram = 0
acertos = 0
perdidos = []            # quem cancelou e a regra não marcou
for aluno in treino:     # para CADA aluno da lista...
    if em_risco(aluno):
        marcados = marcados + 1
    if aluno["cancelou"] == 1:
        cancelaram = cancelaram + 1
        if em_risco(aluno):
            acertos = acertos + 1
        else:
            perdidos.append(aluno["id"])   # append põe um item no fim da lista

print("Alunos analisados:", len(treino))
print("Marcados pela regra:", marcados)
print("Cancelaram de fato:", cancelaram)
print("Marcados que cancelaram:", acertos)
print("Cancelaram sem aviso (ids):", perdidos)
