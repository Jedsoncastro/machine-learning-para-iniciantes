# Separar a base inteira em treino e prova ANTES de qualquer treino.
from trilha import carregar_alunos, separar_treino_prova

alunos = carregar_alunos()
treino, prova = separar_treino_prova(alunos)   # 80% treino, 20% prova

def resumo(nome, grupo):
    c = sum(a["cancelou"] for a in grupo)
    taxa = c / len(grupo)
    print(f"{nome:<7} {len(grupo):>5} alunos, {c:>3} cancelaram ({taxa:.1%})")

resumo("base", alunos)
resumo("treino", treino)
resumo("prova", prova)

# Conferência: nenhum aluno pode estar nos dois lados.
repetidos = {a["id"] for a in treino} & {a["id"] for a in prova}
print("Alunos nos dois lados:", len(repetidos))
