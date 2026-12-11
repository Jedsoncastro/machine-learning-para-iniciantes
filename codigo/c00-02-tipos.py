# Cada valor tem um TIPO, e o tipo decide o que dá para fazer com ele.
# Os valores são do aluno 1141 da Trilha.

meses_assinante = 15     # int   (número inteiro)
horas_mes = 26.8         # float (número com casas decimais; separador é o PONTO)
plano = "mensal"         # str   (texto; sempre entre aspas)
ativo = True             # bool  (só dois valores: True ou False)

print(type(meses_assinante))   # pergunta ao Python: qual é o tipo?
print(type(horas_mes))
print(type(plano))
print(type(ativo))

print(meses_assinante + 1)     # com números, o + soma
print(plano + "!")             # com textos, o + cola um no outro
print("15" + "1")              # parece número, mas é texto: cola!
print(int("15") + 1)           # int() converte o texto em número
