# Na prática: regressão linear com VÁRIAS colunas no scikit-learn.
# Cada coluna ganha o seu peso, e há um termo fixo (bias) no fim.
from sklearn.linear_model import LinearRegression
from trilha import carregar_alunos, separar_treino_prova

treino, prova = separar_treino_prova(carregar_alunos())
treino = [a for a in treino if a["cancelou"] == 0]
prova = [a for a in prova if a["cancelou"] == 0]

for colunas in (["horas_mes"],
                ["horas_mes", "dias_sem_entrar", "meses_assinante",
                 "cursos_concluidos", "idade"]):
    X = [[a[c] for c in colunas] for a in treino]
    y = [a["horas_prox_mes"] for a in treino]
    modelo = LinearRegression().fit(X, y)              # o treino
    palpites = modelo.predict([[a[c] for c in colunas] for a in prova])
    erro = sum(abs(a["horas_prox_mes"] - p)
               for a, p in zip(prova, palpites)) / len(prova)
    print(f"{len(colunas)} coluna(s) | erro médio na prova: {erro:.2f} h")
    for c, peso in zip(colunas, modelo.coef_):
        print(f"   peso de {c:17}: {peso:7.3f}")
    print(f"   bias (termo fixo)        : {modelo.intercept_:7.3f}")
