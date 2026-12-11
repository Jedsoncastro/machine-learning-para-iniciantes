# Caça ao erro: adivinhar o tipo de problema só pelo FORMATO das respostas.
from trilha import carregar_alunos

alunos = carregar_alunos()


def adivinha(respostas):
    """Ingênua: se todas as respostas são números, chuta 'regressão'."""
    if all(isinstance(r, (int, float)) for r in respostas):
        return "regressão"
    return "classificação"


exemplos = {
    "cancelou (0 ou 1)": [a["cancelou"] for a in alunos],
    "horas_prox_mes": [a["horas_prox_mes"] for a in alunos],
    "plano": [a["plano"] for a in alunos],
    "status HTTP da página": [200, 404, 200, 500, 301, 200, 404],
}
for nome, respostas in exemplos.items():
    media = ""
    if adivinha(respostas) == "regressão":
        media = f"  (média: {sum(respostas) / len(respostas):.4g})"
    print(f"{nome:22} -> {adivinha(respostas)}{media}")

# Outra pegadinha de software: número de versão guardado como float.
print("Python 3.10 é mais novo que 3.9? Como float:", 3.10 > 3.9)
