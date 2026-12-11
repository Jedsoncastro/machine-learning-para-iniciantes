# Na prática: cinco algoritmos do scikit-learn, a mesma interface fit/predict.
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from trilha import carregar_alunos, separar_treino_prova


def colunas(a):                 # quatro pistas, já na mesma escala (0 a ~1)
    return [a["dias_sem_entrar"] / 60, a["horas_mes"] / 50,
            a["meses_assinante"] / 36, 1 if a["plano"] == "mensal" else 0]


treino, prova = separar_treino_prova(carregar_alunos())
X_treino = [colunas(a) for a in treino]
y_treino = [a["cancelou"] for a in treino]
X_prova = [colunas(a) for a in prova]
y_prova = [a["cancelou"] for a in prova]

modelos = {
    "ninguém cancela": DummyClassifier(),
    "regressão logística": LogisticRegression(),
    "árvore (2 níveis)": DecisionTreeClassifier(max_depth=2, random_state=0),
    "vizinhos (k = 15)": KNeighborsClassifier(n_neighbors=15),
    "Naive Bayes": GaussianNB(),
}
for nome, modelo in modelos.items():
    modelo.fit(X_treino, y_treino)              # treinar: sempre fit
    p = modelo.predict(X_prova)                 # prever: sempre predict
    acertos = sum(x == y for x, y in zip(p, y_prova))
    achou = sum(x == 1 and y == 1 for x, y in zip(p, y_prova))
    falsos = sum(x == 1 and y == 0 for x, y in zip(p, y_prova))
    print(f"{nome:20} acurácia {acertos / len(y_prova):6.2%}  "
          f"achou {achou:2}  alarmes falsos {falsos:2}")
