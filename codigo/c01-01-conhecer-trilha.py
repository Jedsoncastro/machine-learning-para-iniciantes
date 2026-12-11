# Primeiro contato com a base da Trilha: quantos alunos, quantos cancelaram.
from trilha import carregar_alunos

alunos = carregar_alunos()          # lista de dicionários, um por aluno
total = len(alunos)
cancelaram = sum(a["cancelou"] for a in alunos)   # cancelou vale 1 ou 0

print("Alunos na base:", total)
print("Cancelaram no mês seguinte:", cancelaram)
print(f"Taxa de cancelamento: {cancelaram / total:.1%}")
print()
print("Dois alunos, do jeito que estão guardados:")
for aluno in alunos[:2]:
    print({chave: aluno[chave] for chave in
           ("id", "plano", "horas_mes", "dias_sem_entrar", "cancelou")})
