# Testes de um modelo, do jeito de qualquer software: com assert.
# Se um assert falha, o Python para com AssertionError.
from datetime import date
from trilha import carregar_alunos, separar_treino_prova

_, prova = separar_treino_prova(carregar_alunos())


def dias_sem_entrar(ultimo_acesso: str, hoje: date) -> int:  # uma coluna
    return (hoje - date.fromisoformat(ultimo_acesso)).days


def prever(aluno: dict, limite: float) -> bool:              # o modelo
    return aluno["dias_sem_entrar"] > limite


# 1. Teste de unidade: a coluna é calculada certo?
assert dias_sem_entrar("2026-11-30", date(2026, 12, 1)) == 1
assert dias_sem_entrar("2026-02-28", date(2026, 3, 1)) == 1   # fevereiro
# 2. Teste de contrato: o modelo devolve sempre True ou False?
assert all(isinstance(prever(a, 26.5), bool) for a in prova)
print("testes de unidade e de contrato: ok")

# 3. Porta de qualidade, com o critério combinado ANTES (Capítulo 3):
#    achar pelo menos metade dos que cancelam e acertar 1 em 5 avisos.
RECALL_MINIMO, PRECISAO_MINIMA = 0.50, 0.20
cancelaram = sum(a["cancelou"] for a in prova)
candidatos = {"menor custo (Cap. 11)": 26.5, "mais acertos (Cap. 3)": 51.5,
              "rótulo errado (Cap. 10)": 45.0}
for nome, limite in candidatos.items():
    avisos = [a for a in prova if prever(a, limite)]
    achados = sum(a["cancelou"] for a in avisos)
    recall, precisao = achados / cancelaram, achados / len(avisos)
    try:
        assert recall >= RECALL_MINIMO, f"recall de {recall:.0%}"
        assert precisao >= PRECISAO_MINIMA, f"precisão de {precisao:.0%}"
        print(f"{nome}: aprovado (recall {recall:.0%}, precisão {precisao:.0%})")
    except AssertionError as falha:
        print(f"{nome}: BLOQUEADO, {falha}")
