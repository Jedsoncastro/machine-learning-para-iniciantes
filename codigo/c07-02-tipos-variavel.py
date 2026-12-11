# Os quatro tipos de variável nas colunas da Trilha, com os tipos do Python.
from enum import Enum, IntEnum
from trilha import carregar_alunos


class Plano(Enum):               # NOMINAL: categoria sem ordem
    MENSAL = "mensal"
    ANUAL = "anual"


class Uso(IntEnum):              # ORDINAL: categoria com ordem
    BAIXO = 1
    MEDIO = 2
    ALTO = 3


aluno = carregar_alunos()[0]
plano = Plano(aluno["plano"])
uso = Uso.ALTO if aluno["horas_mes"] >= 25 else (
    Uso.MEDIO if aluno["horas_mes"] >= 10 else Uso.BAIXO)
print(f"Aluno 1: {plano} | Uso.{uso.name} | dias_sem_entrar = "
      f"{aluno['dias_sem_entrar']} | horas_mes = {aluno['horas_mes']}")
print("dias_sem_entrar é", type(aluno["dias_sem_entrar"]).__name__,
      "(DISCRETA: contagem) | horas_mes é", type(aluno["horas_mes"]).__name__,
      "(CONTÍNUA)")
print("Uso.ALTO > Uso.BAIXO?", Uso.ALTO > Uso.BAIXO)
print("'mensal' > 'anual' como texto?", "mensal" > "anual", "<- ordem alfabética!")
try:
    print(Plano.MENSAL > Plano.ANUAL)
except TypeError:
    print("Plano.MENSAL > Plano.ANUAL -> TypeError: plano não tem ordem")
