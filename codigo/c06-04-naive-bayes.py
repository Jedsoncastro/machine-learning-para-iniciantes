# Naive Bayes contando: qual a chance de cancelar de quem é do plano mensal
# e está há mais de 30 dias sem entrar?
from trilha import carregar_alunos, separar_treino_prova

treino, _ = separar_treino_prova(carregar_alunos())
cancelaram = [a for a in treino if a["cancelou"] == 1]
ficaram = [a for a in treino if a["cancelou"] == 0]
mensal = lambda a: a["plano"] == "mensal"
sumido = lambda a: a["dias_sem_entrar"] > 30


def fracao(grupo, pista):
    """Que fração do grupo tem a pista (um número de 0 a 1)."""
    return sum(1 for a in grupo if pista(a)) / len(grupo)


print(f"Treino: {len(cancelaram)} de {len(treino)} cancelaram "
      f"({fracao(treino, lambda a: a['cancelou']):.1%}); ficaram "
      f"{len(ficaram)} ({len(ficaram) / len(treino):.1%})")
for nome, grupo in (("cancelaram", cancelaram), ("ficaram", ficaram)):
    print(f"Entre os que {nome}: mensal {fracao(grupo, mensal):.1%}, "
          f"mais de 30 dias {fracao(grupo, sumido):.1%}")

# Naive Bayes: chance da classe x chance de cada pista dentro da classe.
nota_c = len(cancelaram) / len(treino) * fracao(cancelaram, mensal) \
    * fracao(cancelaram, sumido)
nota_f = len(ficaram) / len(treino) * fracao(ficaram, mensal) \
    * fracao(ficaram, sumido)
print(f"Notas: cancela {nota_c:.4f}, fica {nota_f:.4f}")
print(f"Naive Bayes: chance de cancelar = {nota_c / (nota_c + nota_f):.1%}")

# Conferência: contar direto quem tem as DUAS pistas ao mesmo tempo.
os_dois = [a for a in treino if mensal(a) and sumido(a)]
print(f"Contagem direta: {sum(a['cancelou'] for a in os_dois)} de "
      f"{len(os_dois)} cancelaram = {fracao(os_dois, lambda a: a['cancelou']):.1%}")
