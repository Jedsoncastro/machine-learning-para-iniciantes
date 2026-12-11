# Uma árvore de decisão de 2 níveis, em Python puro, na base da Trilha.
import math
from trilha import carregar_alunos, separar_treino_prova

COLUNAS = ["horas_mes", "dias_sem_entrar", "meses_assinante",
           "cursos_concluidos", "idade", "plano_mensal"]


def entropia(grupo):
    p = sum(a["cancelou"] for a in grupo) / len(grupo)
    if p in (0, 1):
        return 0.0
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def melhor_pergunta(grupo):
    """Testa toda coluna e todo limite; fica com a menor entropia depois."""
    melhor = None
    for col in COLUNAS:
        valores = sorted({a[col] for a in grupo})
        for v1, v2 in zip(valores, valores[1:]):
            lim = (v1 + v2) / 2
            sim = [a for a in grupo if a[col] > lim]
            nao = [a for a in grupo if a[col] <= lim]
            depois = (len(sim) * entropia(sim)
                      + len(nao) * entropia(nao)) / len(grupo)
            if melhor is None or depois < melhor[0]:
                melhor = (depois, col, lim, sim, nao)
    return melhor


def treinar(grupo, nivel):
    """Devolve uma folha (taxa de cancelamento) ou uma pergunta."""
    taxa = sum(a["cancelou"] for a in grupo) / len(grupo)
    if nivel == 0 or taxa in (0, 1):
        return {"taxa": taxa, "n": len(grupo)}
    _, col, lim, sim, nao = melhor_pergunta(grupo)
    return {"col": col, "lim": lim,
            "sim": treinar(sim, nivel - 1), "nao": treinar(nao, nivel - 1)}


def mostrar(no, recuo=""):
    if "taxa" in no:
        print(f"{recuo}folha: {no['n']} alunos, {no['taxa']:.1%} cancelaram")
        return
    for lado in ("sim", "nao"):
        sinal = ">" if lado == "sim" else "<="
        print(f"{recuo}{no['col']} {sinal} {no['lim']}:")
        mostrar(no[lado], recuo + "    ")


def risco(no, aluno):          # inferência: desce a árvore até a folha
    while "taxa" not in no:
        no = no["sim"] if aluno[no["col"]] > no["lim"] else no["nao"]
    return no["taxa"]


alunos = carregar_alunos()
for a in alunos:
    a["plano_mensal"] = 1 if a["plano"] == "mensal" else 0
treino, prova = separar_treino_prova(alunos)
c_treino = sum(a["cancelou"] for a in treino)
print(f"treino: {len(treino)} alunos, {c_treino / len(treino):.1%} cancelaram")
arvore = treinar(treino, nivel=2)
mostrar(arvore)

# Avisa quem cai numa folha com risco de 25% (1 em 4) ou mais.
avisados = [a for a in prova if risco(arvore, a) >= 0.25]
acertos = sum(a["cancelou"] for a in avisados)
total = sum(a["cancelou"] for a in prova)
print(f"prova: {len(prova)} alunos, {total} cancelaram, {len(avisados)} avisados")
print(f"acertos {acertos} | alarmes falsos {len(avisados) - acertos}"
      f" | perdidos {total - acertos}")
print(f"precisão {acertos / len(avisados):.1%} | recall {acertos / total:.1%}")
