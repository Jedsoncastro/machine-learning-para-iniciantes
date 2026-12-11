# Um programa com um erro DE PROPÓSITO, para aprender a ler a mensagem.
# Normalmente o erro para o programa; aqui ele é capturado e impresso
# na tela, para você ver o formato com calma.
import traceback
from pathlib import Path
from trilha import turma_pequena

def media(numeros):
    return sum(numeros) / len(numeros)

treino, prova = turma_pequena()
mensais = [a["horas_mes"] for a in treino if a["plano"] == "mensal"]
print("média dos mensais:", round(media(mensais), 1))
try:
    trimestrais = [a["horas_mes"] for a in treino if a["plano"] == "trimestral"]
    print("média dos trimestrais:", media(trimestrais))   # lista vazia!
except ZeroDivisionError:
    texto = traceback.format_exc()
    pasta = str(Path(__file__).parent) + "/"
    print(texto.replace(pasta, ""))                       # encurta o caminho
