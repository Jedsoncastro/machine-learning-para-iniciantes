# Na prática: o mesmo agrupamento com o KMeans do scikit-learn.
from sklearn.cluster import KMeans
from trilha import carregar_alunos

alunos = carregar_alunos()
X = [[a["horas_mes"] / 50, a["dias_sem_entrar"] / 60] for a in alunos]

modelo = KMeans(n_clusters=4, n_init=5, random_state=1)  # k e nº de sorteios
grupos = modelo.fit_predict(X)            # treina e já devolve o grupo de cada um

print("espalhamento (inertia_):", round(modelo.inertia_, 2))
for j, (h, d) in enumerate(modelo.cluster_centers_):
    print(f"grupo {j}: {list(grupos).count(j):4} alunos, centro em",
          f"{h * 50:4.1f} h e {d * 60:4.1f} dias")
novo = [[30 / 50, 2 / 60]]                # aluno novo: 30 h, 2 dias sem entrar
print("aluno novo (30 h, 2 dias) vai para o grupo", modelo.predict(novo)[0])
