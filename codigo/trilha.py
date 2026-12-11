"""A base de dados da Trilha, a plataforma fictícia de cursos on-line deste livro.

Tudo aqui é INVENTADO, gerado por sorteio com semente fixa: rodando de novo,
sai exatamente a mesma base, em qualquer computador. Por isso cada número do
livro pode ser conferido.

Uso nos outros arquivos:
    from trilha import carregar_alunos, carregar_logins, separar_treino_prova
"""
import math
import random

SEMENTE = 2026
PERFIS = ("maratonista", "constante", "fim de semana", "sumido")


def _limitar(valor, menor, maior):
    return max(menor, min(maior, valor))


def carregar_alunos(quantidade=2000):
    """Devolve uma lista de dicionários, um por aluno.

    Colunas (o que a Trilha sabe de cada aluno):
      id                 número do aluno
      plano              "mensal" ou "anual"
      meses_assinante    há quantos meses assina (1 a 36)
      horas_mes          horas de estudo no último mês
      dias_sem_entrar    dias desde o último acesso
      cursos_concluidos  quantos cursos terminou
      dispositivo        "celular" ou "computador"
      idade              em anos
    Respostas (o que se quer prever):
      cancelou           1 se cancelou a assinatura no mês seguinte, senão 0
      horas_prox_mes     horas de estudo no mês seguinte
    Escondido (só a base sabe; serve para conferir o agrupamento):
      perfil_real        um dos PERFIS
    """
    sorteio = random.Random(SEMENTE)
    alunos = []
    for i in range(1, quantidade + 1):
        perfil = sorteio.choices(PERFIS, weights=(15, 40, 25, 20))[0]
        if perfil == "maratonista":
            horas = sorteio.gauss(38, 6)
            dias = sorteio.gauss(1.5, 1.2)
        elif perfil == "constante":
            horas = sorteio.gauss(16, 4)
            dias = sorteio.gauss(4, 2)
        elif perfil == "fim de semana":
            horas = sorteio.gauss(9, 3)
            dias = sorteio.gauss(12, 3)
        else:  # sumido
            horas = sorteio.gauss(2, 1.5)
            dias = sorteio.gauss(35, 8)
        horas = round(_limitar(horas, 0, 70), 1)
        dias = int(round(_limitar(dias, 0, 60)))

        plano = "anual" if sorteio.random() < 0.35 else "mensal"
        meses = sorteio.randint(1, 36)
        cursos = int(_limitar(round(horas / 12 + meses / 9 + sorteio.gauss(0, 1)), 0, 15))
        dispositivo = "celular" if sorteio.random() < 0.55 else "computador"
        idade = int(_limitar(round(sorteio.gauss(31, 9)), 18, 65))

        # Quem some, estuda pouco, é novo e paga por mês cancela mais.
        nota = (-3.4 + 0.085 * dias - 0.05 * horas
                + (0.7 if plano == "mensal" else -0.8)
                - 0.03 * meses)
        chance = 1 / (1 + math.exp(-nota))
        cancelou = 1 if sorteio.random() < chance else 0

        # Mês seguinte: perto de 90% do mês atual, com variação.
        prox = 0 if cancelou else _limitar(0.9 * horas + sorteio.gauss(0, 2.5), 0, 80)

        alunos.append({
            "id": i, "plano": plano, "meses_assinante": meses,
            "horas_mes": horas, "dias_sem_entrar": dias,
            "cursos_concluidos": cursos, "dispositivo": dispositivo,
            "idade": idade, "cancelou": cancelou,
            "horas_prox_mes": round(prox, 1), "perfil_real": perfil,
        })
    return alunos


def carregar_logins(quantidade=5000):
    """Devolve uma lista de logins (entradas na conta) de um mês.

    Colunas: hora (0 a 23), distancia_km (de onde o aluno costuma entrar),
    tentativas_senha (até acertar), aparelho_novo (1 ou 0).
    Resposta: invasao (1 se a conta foi invadida, senão 0). É RARO.
    """
    sorteio = random.Random(SEMENTE + 1)
    logins = []
    for i in range(1, quantidade + 1):
        invasao = 1 if sorteio.random() < 0.012 else 0
        if invasao:
            hora = sorteio.choice([0, 1, 2, 3, 4, 5, 13, 22, 23])
            distancia = round(sorteio.uniform(80, 2500))
            tentativas = sorteio.randint(1, 6)
            novo = 1 if sorteio.random() < 0.85 else 0
        else:
            hora = int(_limitar(round(sorteio.gauss(19, 4)), 0, 23))
            distancia = round(abs(sorteio.gauss(0, 12)))
            if sorteio.random() < 0.03:          # viagem de verdade
                distancia = round(sorteio.uniform(100, 1500))
            tentativas = 1 if sorteio.random() < 0.85 else sorteio.randint(2, 3)
            novo = 1 if sorteio.random() < 0.06 else 0
        logins.append({"id": i, "hora": hora, "distancia_km": distancia,
                       "tentativas_senha": tentativas, "aparelho_novo": novo,
                       "invasao": invasao})
    return logins


def separar_treino_prova(linhas, fracao_prova=0.2):
    """Embaralha (sempre do mesmo jeito) e separa em treino e prova."""
    copia = list(linhas)
    random.Random(SEMENTE + 2).shuffle(copia)
    corte = int(len(copia) * (1 - fracao_prova))
    return copia[:corte], copia[corte:]


def amostra(linhas, campo, quantos, semente=0):
    """Sorteia (sempre igual) uma amostra pequena, com quantos[valor]
    linhas para cada valor do campo. Ex.: amostra(alunos, "cancelou", {1: 5, 0: 11})."""
    sorteio = random.Random(SEMENTE + 100 + semente)
    escolhidas = []
    for valor, n in quantos.items():
        grupo = [x for x in linhas if x[campo] == valor]
        escolhidas += sorteio.sample(grupo, n)
    sorteio.shuffle(escolhidas)
    return escolhidas


def turma_pequena():
    """16 alunos para treinar e 8 para a prova, usados nas simulações
    e nos primeiros códigos do livro (para caber na tela)."""
    alunos = carregar_alunos()
    treino = amostra(alunos, "cancelou", {1: 5, 0: 11}, semente=1)
    usados = {a["id"] for a in treino}
    resto = [a for a in alunos if a["id"] not in usados]
    prova = amostra(resto, "cancelou", {1: 3, 0: 5}, semente=2)
    return treino, prova
