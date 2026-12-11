# Programação comum: EU escrevo a regra e o computador só a executa.
from trilha import turma_pequena

def vai_cancelar(aluno):
    # Palpite de quem escreveu: "quem estudou menos de 5 horas cancela".
    return aluno["horas_mes"] < 5

treino, prova = turma_pequena()     # 16 alunos com a resposta conhecida
acertos = 0
for aluno in treino:
    palpite = 1 if vai_cancelar(aluno) else 0
    if palpite == aluno["cancelou"]:
        acertos += 1
    else:
        print("errou o aluno", aluno["id"], "| horas:", aluno["horas_mes"],
              "| cancelou:", aluno["cancelou"])

print(f"Regra escrita à mão: acertou {acertos} de {len(treino)}")
