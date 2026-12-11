# Escolher o k sem espiar a prova: um pedaço do treino vira "validação".
from trilha import carregar_alunos, separar_treino_prova

treino, prova = separar_treino_prova(carregar_alunos())   # 1.600 e 400
sub_treino, validacao = treino[:1200], treino[1200:]      # 1.200 e 400


def palpite(base, aluno, k):
    def dist2(a):     # distância ao quadrado, colunas normalizadas (60 e 50)
        dd = (a["dias_sem_entrar"] - aluno["dias_sem_entrar"]) / 60
        dh = (a["horas_mes"] - aluno["horas_mes"]) / 50
        return dd ** 2 + dh ** 2
    perto = sorted(base, key=dist2)[:k]
    return 1 if sum(a["cancelou"] for a in perto) > k / 2 else 0


def medir(base, casos, k):
    p = [palpite(base, a, k) for a in casos]
    acertos = sum(x == a["cancelou"] for x, a in zip(p, casos))
    achados = sum(x == 1 and a["cancelou"] == 1 for x, a in zip(p, casos))
    return acertos, achados


total = sum(a["cancelou"] for a in validacao)
print(f"Validação: {len(validacao)} alunos, {total} cancelaram "
      f"('ninguém cancela' acerta {len(validacao) - total})")
melhor = None
for k in (1, 3, 5, 9, 15, 25):
    acertos, achados = medir(sub_treino, validacao, k)
    print(f"  k = {k:2}: {acertos} acertos, achou {achados} cancelamentos")
    if melhor is None or acertos > melhor[0]:
        melhor = (acertos, k)

k = melhor[1]
acertos, achados = medir(treino, prova, k)       # a prova, uma vez só
print(f"Escolhido k = {k}. Na prova: {acertos} de {len(prova)} acertos "
      f"({acertos / len(prova):.2%}), achou {achados} de "
      f"{sum(a['cancelou'] for a in prova)} cancelamentos")
