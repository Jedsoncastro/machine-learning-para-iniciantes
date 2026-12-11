# Autossupervisionado: o gabarito sai do próprio dado. Aqui o "dado" são
# linhas de código (INVENTADAS); cada pedaço vira o gabarito do anterior.
import re
from collections import Counter

codigo = [
    "for aluno in alunos:",
    "if aluno.cancelou:",
    "for login in logins:",
    "if login.invasao:",
    "for aluno in turma:",
]

def pedacos(linha):                   # palavras e símbolos, separados
    return re.findall(r"\w+|[^\w\s]", linha)

exemplos = []
for linha in codigo:
    p = pedacos(linha)
    for i in range(1, len(p)):        # contexto = o que veio antes
        exemplos.append((" ".join(p[:i]), p[i]))   # gabarito = o próximo
for contexto, gabarito in exemplos[:4]:
    print(f"contexto: {contexto:20} -> gabarito: {gabarito}")
print(len(codigo), "linhas viraram", len(exemplos), "exemplos, sem ninguém anotar")

# Um "autocompletar" mínimo: conta o que costuma vir depois de cada pedaço.
depois = {}
for contexto, gabarito in exemplos:
    ultimo = contexto.split()[-1]
    depois.setdefault(ultimo, Counter())[gabarito] += 1
for palavra in ("for", "in", "if"):
    print(f"depois de '{palavra}', o mais comum é:", depois[palavra].most_common(2))
