# As quatro perguntas da Trilha e a FORMA da resposta de cada uma.
from trilha import carregar_alunos, carregar_logins

alunos = carregar_alunos()
logins = carregar_logins()

# 1) Classificação: a resposta é uma categoria (aqui, 1 = cancelou, 0 = ficou).
valores = sorted({a["cancelou"] for a in alunos})
print("cancelou        -> valores possíveis:", valores)

# 2) Regressão: a resposta é um número.
print("horas_prox_mes  -> três exemplos:", [a["horas_prox_mes"] for a in alunos[:3]])

# 3) Agrupamento: não há coluna de resposta para treinar.
#    (perfil_real existe na base só para conferir no fim; o modelo não a vê.)
print("perfis          -> ninguém diz quais são; o algoritmo terá de achar")

# 4) Anomalia: a resposta é sim/não, mas o "sim" é raro.
invasoes = sum(x["invasao"] for x in logins)
print(f"invasao         -> {invasoes} de {len(logins)} logins "
      f"({invasoes / len(logins):.1%})")
