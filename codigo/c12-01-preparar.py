# Projeto Trilha, etapas 1 a 3 (solução de referência):
# enquadrar o problema, separar treino e prova, medir as linhas de base.
from trilha import carregar_alunos, separar_treino_prova

PERDIDO, ALARME = 4, 1          # custo combinado antes (Capítulo 11)

# Etapa 1. Enquadrar: com gabarito (coluna cancelou, 0 ou 1).
print("problema: supervisionado, classificação binária (cancelou: 0 ou 1)")

# Etapa 2. Separar, e conferir que nenhum aluno está nos dois lados.
alunos = carregar_alunos()
treino, prova = separar_treino_prova(alunos)
assert not {a["id"] for a in treino} & {a["id"] for a in prova}
cancelaram = sum(a["cancelou"] for a in prova)
print(f"treino: {len(treino)} | prova: {len(prova)}, {cancelaram} cancelaram")


# Etapa 3. Linhas de base: dois "modelos" que não aprendem nada.
def placar(avisar):
    achados = sum(a["cancelou"] and avisar(a) for a in prova)
    falsos = sum(not a["cancelou"] and avisar(a) for a in prova)
    certos = len(prova) - (cancelaram - achados) - falsos
    custo = PERDIDO * (cancelaram - achados) + ALARME * falsos
    return certos / len(prova), achados, falsos, custo


print("linha de base       acurácia  achados  falsos  custo")
for nome, regra in (("ninguém cancela", lambda a: False),
                    ("avisar todo mundo", lambda a: True)):
    acc, achados, falsos, custo = placar(regra)
    print(f"{nome:<19}{acc:>9.1%}{achados:>9}{falsos:>8}{custo:>7}")
