# Quatro estratégias, a mesma interface (treinar / prever), a mesma prova.
from trilha import carregar_alunos, separar_treino_prova


class NinguemCancela:                  # linha de base do Capítulo 3
    def treinar(self, alunos):
        pass

    def prever(self, aluno):
        return 0


class RegraUmLimite:                   # Capítulo 1: "dias > limite"
    def treinar(self, alunos):
        valores = sorted({a["dias_sem_entrar"] for a in alunos})
        cortes = [(x + y) / 2 for x, y in zip(valores, valores[1:])]
        self.limite = max(cortes, key=lambda c: sum(
            (a["dias_sem_entrar"] > c) == (a["cancelou"] == 1) for a in alunos))

    def prever(self, aluno):
        return 1 if aluno["dias_sem_entrar"] > self.limite else 0


class Vizinhos:                        # KNN da Parte 6.3
    def __init__(self, k):
        self.k = k

    def treinar(self, alunos):
        self.antigos = alunos          # treinar = guardar tudo

    def prever(self, aluno):
        def d2(a):
            return (((a["dias_sem_entrar"] - aluno["dias_sem_entrar"]) / 60) ** 2
                    + ((a["horas_mes"] - aluno["horas_mes"]) / 50) ** 2)
        perto = sorted(self.antigos, key=d2)[:self.k]
        return 1 if sum(a["cancelou"] for a in perto) > self.k / 2 else 0


def pistas(a):                         # três pistas em faixas, para contar
    d, h = a["dias_sem_entrar"], a["horas_mes"]
    return (a["plano"], 0 if d <= 7 else 1 if d <= 20 else 2 if d <= 40 else 3,
            0 if h < 5 else 1 if h < 15 else 2)


class NaiveBayes:                      # Parte 6.4, agora com três pistas
    def treinar(self, alunos):
        self.grupos = {c: [pistas(a) for a in alunos if a["cancelou"] == c]
                       for c in (0, 1)}
        self.total = len(alunos)

    def prever(self, aluno):
        notas = {}
        for c, grupo in self.grupos.items():
            nota = len(grupo) / self.total
            for i, valor in enumerate(pistas(aluno)):
                nota *= sum(1 for p in grupo if p[i] == valor) / len(grupo)
            notas[c] = nota
        return 1 if notas[1] > notas[0] else 0


treino, prova = separar_treino_prova(carregar_alunos())
print(f"Prova: {len(prova)} alunos, {sum(a['cancelou'] for a in prova)} cancelaram")
for nome, modelo in (("ninguém cancela", NinguemCancela()),
                     ("regra de um limite", RegraUmLimite()),
                     ("vizinhos (k = 15)", Vizinhos(15)),
                     ("Naive Bayes", NaiveBayes())):
    modelo.treinar(treino)                         # a mesma chamada para todos
    p = [modelo.prever(a) for a in prova]
    acertos = sum(x == a["cancelou"] for x, a in zip(p, prova))
    achou = sum(x == 1 and a["cancelou"] == 1 for x, a in zip(p, prova))
    falsos = sum(x == 1 and a["cancelou"] == 0 for x, a in zip(p, prova))
    print(f"{nome:19} acurácia {acertos / len(prova):6.2%}  "
          f"achou {achou:2}  alarmes falsos {falsos:2}")
