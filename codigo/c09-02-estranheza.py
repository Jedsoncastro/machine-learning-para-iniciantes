# Pontuação de estranheza: SEM olhar a coluna invasao, medir quanto cada
# login foge do normal. Em cada coluna, conta quantos desvios ele está
# longe da média; a pontuação é a soma.
import statistics
from trilha import carregar_logins

logins = carregar_logins()
COLUNAS = ["hora", "distancia_km", "tentativas_senha", "aparelho_novo"]
media = {c: statistics.mean(x[c] for x in logins) for c in COLUNAS}
desvio = {c: statistics.pstdev(x[c] for x in logins) for c in COLUNAS}
for c in COLUNAS:
    print(f"{c:16} média {media[c]:6.2f}   desvio {desvio[c]:6.2f}")

def estranheza(x):
    return sum(abs(x[c] - media[c]) / desvio[c] for c in COLUNAS)

ranking = sorted(logins, key=estranheza, reverse=True)
def descrever(x):
    return (f"{x['hora']:2} h, {x['distancia_km']:4} km, "
            f"{x['tentativas_senha']} tentativa(s), "
            f"aparelho novo: {x['aparelho_novo']}")

for x in ranking[:3]:
    print(f"login {x['id']:4}: {estranheza(x):4.1f} desvios ({descrever(x)})")
# Só agora, para conferir, olhamos a resposta:
for topo in (57, 100):
    achadas = sum(x["invasao"] for x in ranking[:topo])
    print(f"entre os {topo} mais estranhos: {achadas} invasões e",
          f"{topo - achadas} logins normais")

# Um invasor cuidadoso (INVENTADO): entra no horário de costume, de perto,
# acerta a senha de primeira, no aparelho de sempre.
cuidadoso = {"hora": 20, "distancia_km": 15, "tentativas_senha": 1,
             "aparelho_novo": 0}
mais_estranhos = sum(1 for x in logins if estranheza(x) > estranheza(cuidadoso))
print(f"invasor cuidadoso: {estranheza(cuidadoso):.1f} desvios;",
      f"{mais_estranhos} logins do mês parecem mais estranhos que ele")
