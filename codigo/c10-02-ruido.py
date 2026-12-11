# Ruído: colunas sem relação nenhuma com o cancelamento. Damos a cada
# aluno 20 colunas sorteadas (como signo ou número da sorte) e deixamos
# o algoritmo do Capítulo 1 escolher a melhor coluna na turma pequena.
import random
from trilha import carregar_alunos, turma_pequena

treino, _ = turma_pequena()
usados = {a["id"] for a in treino}
prova = [a for a in carregar_alunos() if a["id"] not in usados]

sorteio = random.Random(0)
for aluno in treino + prova:
    for k in range(1, 21):
        aluno[f"ruido_{k:02}"] = sorteio.randint(1, 100)


def regra(aluno, coluna, limite, sinal):
    valor = aluno[coluna]
    return valor > limite if sinal == ">" else valor < limite


def erros(linhas, coluna, limite, sinal):
    return sum(regra(a, coluna, limite, sinal) != bool(a["cancelou"])
               for a in linhas)


def treinar(linhas, coluna):
    """Testa todo limite (no meio de dois valores) e os dois sentidos."""
    v = sorted({a[coluna] for a in linhas})
    opcoes = [((v[i] + v[i + 1]) / 2, s) for i in range(len(v) - 1)
              for s in (">", "<")]
    return min(opcoes, key=lambda o: erros(linhas, coluna, *o))


colunas = ["dias_sem_entrar", "id"] + [f"ruido_{k:02}" for k in range(1, 21)]
ranking = sorted(colunas, key=lambda c: erros(treino, c, *treinar(treino, c)))
cancelaram = sum(a["cancelou"] for a in prova)
print(f"treino: {len(treino)} alunos | prova: {len(prova)} alunos, "
      f"{cancelaram} cancelaram")
print("coluna           regra    erros no   na prova:   alarmes")
print("                          treino     achados     falsos")
for col in ranking[:3] + ["id"]:
    lim, s = treinar(treino, col)
    avisados = [a for a in prova if regra(a, col, lim, s)]
    achados = sum(a["cancelou"] for a in avisados)
    print(f"{col:<16} {s} {lim:<7}{erros(treino, col, lim, s):>5}"
          f"{achados:>12}{len(avisados) - achados:>11}")
