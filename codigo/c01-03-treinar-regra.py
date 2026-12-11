# Machine learning: o computador PROCURA a regra "cancela se coluna > limite"
# que menos erra nos 16 alunos de treino (busca exaustiva).
from trilha import turma_pequena

COLUNAS = ["horas_mes", "dias_sem_entrar", "meses_assinante"]

def contar_erros(alunos, coluna, limite):
    erros = 0
    for a in alunos:
        palpite = 1 if a[coluna] > limite else 0
        if palpite != a["cancelou"]:
            erros += 1
    return erros

def treinar(alunos):
    melhor = None                    # (erros, coluna, limite)
    for coluna in COLUNAS:
        valores = sorted({a[coluna] for a in alunos})
        # Limites candidatos: o ponto do meio entre dois valores vizinhos.
        for v1, v2 in zip(valores, valores[1:]):
            limite = (v1 + v2) / 2
            erros = contar_erros(alunos, coluna, limite)
            if melhor is None or erros < melhor[0]:
                melhor = (erros, coluna, limite)
    return melhor

treino, prova = turma_pequena()
erros, coluna, limite = treinar(treino)
print(f"Regra aprendida: cancela se {coluna} > {limite}")
print(f"No treino: {erros} erro(s) em {len(treino)} alunos")

erros_prova = contar_erros(prova, coluna, limite)
acertos = len(prova) - erros_prova
print(f"Na prova (alunos novos): acertou {acertos} de {len(prova)}")
for a in prova:                      # mostra quem a regra errou na prova
    if (1 if a[coluna] > limite else 0) != a["cancelou"]:
        print("  errou o aluno", a["id"], "|", coluna, "=", a[coluna],
              "| cancelou:", a["cancelou"])
