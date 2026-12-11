# Dois "modelos" fazem a prova do treino e a prova de verdade.
from trilha import turma_pequena

treino, prova = turma_pequena()

# Modelo 1, o DECOREBA: guarda a resposta de cada id que viu no treino.
memoria = {a["id"]: a["cancelou"] for a in treino}
def decoreba(aluno):
    return memoria.get(aluno["id"], 0)   # id desconhecido: chuta "ficou"

# Modelo 2, a REGRA aprendida no Capítulo 1.
def regra(aluno):
    return 1 if aluno["dias_sem_entrar"] > 14.5 else 0

def nota(modelo, alunos):
    certos = sum(modelo(a) == a["cancelou"] for a in alunos)
    return f"{certos} de {len(alunos)} ({certos / len(alunos):.1%})"

for nome, modelo in (("decoreba", decoreba), ("regra", regra)):
    print(f"{nome:<9} treino: {nota(modelo, treino):<17}",
          f"prova: {nota(modelo, prova)}")
