# Multiclasse: e se a equipe tivesse etiquetado o perfil de cada aluno?
# (a base guarda o perfil_real escondido; aqui fingimos que ele é o gabarito)
from collections import Counter
from trilha import carregar_alunos, separar_treino_prova, PERFIS

treino, prova = separar_treino_prova(carregar_alunos())


def palpite(aluno, k=5):           # o KNN do Capítulo 6, agora com 4 classes
    def d2(a):
        return (((a["dias_sem_entrar"] - aluno["dias_sem_entrar"]) / 60) ** 2
                + ((a["horas_mes"] - aluno["horas_mes"]) / 50) ** 2)
    perto = sorted(treino, key=d2)[:k]
    return Counter(a["perfil_real"] for a in perto).most_common(1)[0][0]


tabela = Counter((a["perfil_real"], palpite(a)) for a in prova)
certos = sum(tabela[(p, p)] for p in PERFIS)
print(f"Acertou o perfil de {certos} de {len(prova)} alunos da prova")
print("linha = perfil real; coluna = palpite do modelo")
print(" " * 14 + "".join(f"{p:>14}" for p in PERFIS))
for real in PERFIS:
    print(f"{real:14}" + "".join(f"{tabela[(real, p)]:>14}" for p in PERFIS))
