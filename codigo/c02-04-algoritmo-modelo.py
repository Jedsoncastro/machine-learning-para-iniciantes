# Algoritmo (o template com campos vazios) x modelo (a configuração preenchida).
import json
from trilha import turma_pequena

COLUNAS = ["horas_mes", "dias_sem_entrar", "meses_assinante"]

def treinar(alunos):
    """O ALGORITMO: sabe procurar, mas não sabe a resposta."""
    melhor, comparacoes = None, 0
    for coluna in COLUNAS:
        valores = sorted({a[coluna] for a in alunos})
        for v1, v2 in zip(valores, valores[1:]):
            limite = (v1 + v2) / 2
            certos = 0
            for a in alunos:
                comparacoes += 1
                certos += (1 if a[coluna] > limite else 0) == a["cancelou"]
            if melhor is None or certos > melhor["acertos_treino"]:
                melhor = {"coluna": coluna, "limite": limite,
                          "acertos_treino": certos}
    return melhor, comparacoes

def prever(modelo, aluno):
    """A INFERÊNCIA: usa o modelo pronto; uma comparação por aluno."""
    return 1 if aluno[modelo["coluna"]] > modelo["limite"] else 0

treino, prova = turma_pequena()
modelo, comparacoes = treinar(treino)          # o "build"
artefato = json.dumps(modelo)                  # o que se guarda e versiona
print("Comparações feitas no treino:", comparacoes)
print("Artefato (texto JSON):", artefato)
print("Tamanho do artefato:", len(artefato), "caracteres")

carregado = json.loads(artefato)               # outro programa, outro dia
novo = {"horas_mes": 12.0, "dias_sem_entrar": 3, "meses_assinante": 8}
print("Palpite para um aluno novo (inventado):", prever(carregado, novo))
