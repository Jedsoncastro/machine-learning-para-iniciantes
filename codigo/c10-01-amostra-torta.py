# Amostra torta: a Trilha quer saber quantos alunos vão cancelar e manda
# uma pesquisa por e-mail. Só que quem some da plataforma some também do
# e-mail. As chances de responder abaixo são INVENTADAS para o exemplo.
import random
from trilha import carregar_alunos

alunos = carregar_alunos()
sorteio = random.Random(1936)


def responde_email(aluno):
    dias = aluno["dias_sem_entrar"]
    if dias <= 7:
        chance = 0.60        # entrou nesta semana: costuma responder
    elif dias <= 20:
        chance = 0.25
    else:
        chance = 0.03        # sumido: quase nunca abre o e-mail
    return sorteio.random() < chance


def taxa(grupo):
    return sum(a["cancelou"] for a in grupo) / len(grupo)


def fatia(grupo, perfil):
    return sum(a["perfil_real"] == perfil for a in grupo) / len(grupo)


respostas = [a for a in alunos if responde_email(a)]
honesta = random.Random(1).sample(alunos, len(respostas))  # sorteio justo

print(f"base inteira:     {len(alunos)} alunos, {taxa(alunos):.1%} cancelam")
print(f"responderam:      {len(respostas)} alunos, {taxa(respostas):.1%} cancelam")
print(f"sorteio do mesmo: {len(honesta)} alunos, {taxa(honesta):.1%} cancelam")
print()
print("perfil          base  responderam  sorteio")
for p in ("maratonista", "constante", "fim de semana", "sumido"):
    print(f"{p:<14}{fatia(alunos, p):>6.0%}{fatia(respostas, p):>13.0%}"
          f"{fatia(honesta, p):>9.0%}")
