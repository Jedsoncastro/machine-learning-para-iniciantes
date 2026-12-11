# Mudança no tempo: a regra do Capítulo 1 (dias_sem_entrar > 14,5) foi
# treinada num mês comum. Em julho, metade dos alunos viaja de férias:
# fica 15 dias a mais sem entrar, mas volta em agosto. Ninguém a mais
# cancela. A mudança é INVENTADA para o exemplo; o resto é a Trilha.
import random
from trilha import carregar_alunos, separar_treino_prova

_, prova = separar_treino_prova(carregar_alunos())
sorteio = random.Random(7)

julho = []
for aluno in prova:
    copia = dict(aluno)
    if sorteio.random() < 0.5:              # este aluno viajou
        copia["dias_sem_entrar"] += 15
    julho.append(copia)


def placar(linhas, limite=14.5):
    avisados = [a for a in linhas if a["dias_sem_entrar"] > limite]
    achados = sum(a["cancelou"] for a in avisados)
    media = sum(a["dias_sem_entrar"] for a in linhas) / len(linhas)
    return len(avisados), achados, len(avisados) - achados, media


print("mês          avisos  achados  alarmes falsos  média de dias")
for nome, linhas in (("mês comum", prova), ("julho", julho)):
    avisos, achados, falsos, media = placar(linhas)
    print(f"{nome:<12}{avisos:>7}{achados:>9}{falsos:>16}{media:>15.1f}")
print("cancelaram de verdade nos dois meses:", sum(a["cancelou"] for a in prova))
