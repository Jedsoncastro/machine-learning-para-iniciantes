# Uma REGRA ESCRITA À MÃO: uma pessoa escolheu o 30 e o "mensal".

def em_risco(aluno):
    if aluno["dias_sem_entrar"] > 30 and aluno["plano"] == "mensal":
        return True                  # SE as duas condições valem: em risco
    else:
        return False                 # SENÃO: fora de risco

# Três alunos do treino da Trilha (só as colunas que a regra usa)
a1654 = {"plano": "mensal", "dias_sem_entrar": 39, "cancelou": 1}
a1141 = {"plano": "mensal", "dias_sem_entrar": 3, "cancelou": 0}
a412 = {"plano": "anual", "dias_sem_entrar": 39, "cancelou": 1}

print("aluno 1654:", em_risco(a1654), "| cancelou de fato:", a1654["cancelou"])
print("aluno 1141:", em_risco(a1141), "| cancelou de fato:", a1141["cancelou"])
print("aluno  412:", em_risco(a412), "| cancelou de fato:", a412["cancelou"])
