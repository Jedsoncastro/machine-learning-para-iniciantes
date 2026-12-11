# O ciclo completo em quatro etapas: dados -> treino -> prova -> uso.
from trilha import turma_pequena

COLUNAS = ["horas_mes", "dias_sem_entrar", "meses_assinante"]

def palpite(modelo, aluno):          # o modelo é só (coluna, limite)
    coluna, limite = modelo
    return 1 if aluno[coluna] > limite else 0

def acertos(modelo, alunos):
    return sum(palpite(modelo, a) == a["cancelou"] for a in alunos)

def treinar(alunos):
    candidatos = []
    for coluna in COLUNAS:
        valores = sorted({a[coluna] for a in alunos})
        for v1, v2 in zip(valores, valores[1:]):
            candidatos.append((coluna, (v1 + v2) / 2))
    return max(candidatos, key=lambda m: acertos(m, alunos))

# 1. Dados: exemplos do passado, já com a resposta.
treino, prova = turma_pequena()
# 2. Treino: o algoritmo devolve o modelo.
modelo = treinar(treino)
print("Modelo treinado:", modelo)
# 3. Prova: alunos que o treino nunca viu.
print(f"Prova: {acertos(modelo, prova)} de {len(prova)} certos")
# 4. Uso: um aluno de hoje, sem resposta ainda (dados inventados).
hoje = {"horas_mes": 2.5, "dias_sem_entrar": 21, "meses_assinante": 4}
if palpite(modelo, hoje) == 1:
    print("Aluno de hoje: risco de cancelar. Mandar mensagem de apoio.")
else:
    print("Aluno de hoje: sem alerta.")
