# Monitoramento: os alunos que chegam ao serviço ainda se parecem com os
# do treino? O alarme olha só as ENTRADAS; não precisa esperar o fim do
# mês para saber quem cancelou. Julho com férias é o do código c10-04.
import random
from trilha import carregar_alunos, separar_treino_prova

LIMITE = 26.5                                    # o modelo da Parte 11.2
treino, prova = separar_treino_prova(carregar_alunos())
sorteio = random.Random(7)
julho = [dict(a, dias_sem_entrar=a["dias_sem_entrar"] + 15)
         if sorteio.random() < 0.5 else dict(a) for a in prova]


def retrato(linhas):
    """Duas medidas simples das entradas: fração avisada e média de dias."""
    avisados = sum(a["dias_sem_entrar"] > LIMITE for a in linhas) / len(linhas)
    media = sum(a["dias_sem_entrar"] for a in linhas) / len(linhas)
    return avisados, media


base_av, base_media = retrato(treino)
print(f"treino:   {base_av:.0%} avisados, média de {base_media:.1f} dias")
for nome, linhas in (("dezembro", prova), ("julho", julho)):
    av, media = retrato(linhas)
    alarme = av > 1.5 * base_av                  # regra combinada da equipe
    situacao = "ALERTA: investigar antes de confiar" if alarme else "ok"
    print(f"{nome:<9} {av:.0%} avisados, média de {media:.1f} dias -> {situacao}")
