# O ciclo CHUTA, COMPARA, AJUSTA: o W aprende um aluno de cada vez.
from trilha import carregar_alunos, amostra

alunos = carregar_alunos()
ficaram = [a for a in alunos if a["cancelou"] == 0]
turma = amostra(ficaram, "plano", {"mensal": 8, "anual": 6}, semente=5)

W = 0.0        # começa sem saber nada
TAXA = 0.001   # taxa de aprendizado: o tamanho de cada empurrão

for a in turma:
    x, y = a["horas_mes"], a["horas_prox_mes"]
    chute = W * x                 # 1. chuta
    erro = y - chute              # 2. compara com o gabarito
    W = W + TAXA * erro * x       # 3. ajusta: empurra W na direção do erro
    print(f"x = {x:4.1f}  chutou {chute:4.1f}  era {y:4.1f}"
          f"  erro {erro:5.1f}  ->  W = {W:.3f}")
