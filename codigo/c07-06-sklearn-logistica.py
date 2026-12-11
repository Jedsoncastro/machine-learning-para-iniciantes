# Na prática: regressão LINEAR x regressão LOGÍSTICA para prever "cancelou".
from sklearn.linear_model import LinearRegression, LogisticRegression
from trilha import carregar_alunos, separar_treino_prova

treino, _ = separar_treino_prova(carregar_alunos())
X = [[a["dias_sem_entrar"]] for a in treino]    # uma pista só
y = [a["cancelou"] for a in treino]             # 0 = ficou, 1 = cancelou

linear = LinearRegression().fit(X, y)
logistica = LogisticRegression().fit(X, y)

novos = [[0], [15], [30], [45], [60]]           # dias sem entrar
saida_linear = linear.predict(novos)
classes = logistica.predict(novos)
chances = logistica.predict_proba(novos)[:, 1]  # coluna 1 = chance de cancelar
print("dias | linear devolve | logística: classe e chance de cancelar")
for x, lin, c, p in zip(novos, saida_linear, classes, chances):
    print(f"{x[0]:4} | {lin:14.3f} | {c}  ({p:.1%})")
