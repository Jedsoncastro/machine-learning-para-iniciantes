# Uma regra de um limite para achar invasões, treinada nos 16 logins da
# simulação e conferida nos 8 da prova e depois nos 5.000 logins do mês.
from trilha import carregar_logins, amostra

logins = carregar_logins()
treino = amostra(logins, "invasao", {1: 4, 0: 12}, semente=3)
usados = {x["id"] for x in treino}
prova = amostra([x for x in logins if x["id"] not in usados],
                "invasao", {1: 2, 0: 6}, semente=4)
COLUNAS = ["hora", "distancia_km", "tentativas_senha"]

def placar(linhas, col, limite):          # (acertos, alarmes falsos, perdidas)
    acertos = alarmes = perdidas = 0
    for x in linhas:
        palpite = 1 if x[col] > limite else 0
        if palpite == x["invasao"]:
            acertos += 1
        elif palpite == 1:
            alarmes += 1
        else:
            perdidas += 1
    return acertos, alarmes, perdidas

melhor = None                             # a mesma busca da simulação
for col in COLUNAS:
    valores = sorted({x[col] for x in treino})
    for a, b in zip(valores, valores[1:]):
        erros = len(treino) - placar(treino, col, (a + b) / 2)[0]
        if melhor is None or erros < melhor[2]:
            melhor = (col, (a + b) / 2, erros)
col, limite, erros = melhor
print(f"regra achada: invasão se {col} > {limite} ({erros} erro(s) no treino)")
for nome, linhas in [("prova", prova), ("mês inteiro", logins)]:
    ac, fa, pe = placar(linhas, col, limite)
    invasoes = sum(x["invasao"] for x in linhas)
    print(f"{nome} ({len(linhas)} logins): acertou {ac};",
          f"achou {invasoes - pe} de {invasoes} invasões; {fa} alarmes falsos")
total = sum(x["invasao"] for x in logins)
print(f"invasões no mês: {total} ({total / len(logins):.1%} dos logins);",
      f"'nunca é invasão' acertaria {len(logins) - total}")
