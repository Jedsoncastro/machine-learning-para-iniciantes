# Os números com vírgula do computador (float) são aproximados.
import math

print("0.1 + 0.2 =", 0.1 + 0.2)
print("0.1 + 0.2 == 0.3 ?", 0.1 + 0.2 == 0.3)
print("O 0.1 guardado, com 20 casas:", f"{0.1:.20f}")

# Duas colunas horas_mes reais da Trilha (alunos 412 e 1141) somadas:
print("1.1 + 26.8 =", 1.1 + 26.8)

# Como comparar floats do jeito certo: "perto o bastante".
print("math.isclose(0.1 + 0.2, 0.3) ?", math.isclose(0.1 + 0.2, 0.3))
print("Arredondado para mostrar:", round(1.1 + 26.8, 1))

# O limite 14.5 da regra é exato: metades cabem certinho no formato binário.
print("(14 + 15) / 2 == 14.5 ?", (14 + 15) / 2 == 14.5)
