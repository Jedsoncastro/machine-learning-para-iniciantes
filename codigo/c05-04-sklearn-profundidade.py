# Na prática: a árvore do scikit-learn, cada vez mais funda.
# Compare o acerto no TREINO com o acerto na PROVA.
from sklearn.tree import DecisionTreeClassifier
from trilha import carregar_alunos, separar_treino_prova

COLUNAS = ["horas_mes", "dias_sem_entrar", "meses_assinante",
           "cursos_concluidos", "idade"]


def tabela(grupo):
    X = [[a[c] for c in COLUNAS] + [1 if a["plano"] == "mensal" else 0]
         for a in grupo]
    return X, [a["cancelou"] for a in grupo]


treino, prova = separar_treino_prova(carregar_alunos())
X_tr, y_tr = tabela(treino)
X_pr, y_pr = tabela(prova)

print("profundidade | folhas | acerto no treino | acerto na prova")
for prof in (1, 2, 3, 5, 8, None):          # None = sem limite
    arvore = DecisionTreeClassifier(criterion="entropy", max_depth=prof,
                                    random_state=0)
    arvore.fit(X_tr, y_tr)
    print(f"{str(prof):>12} | {arvore.get_n_leaves():6} |"
          f" {arvore.score(X_tr, y_tr):15.2%} | {arvore.score(X_pr, y_pr):14.2%}")
