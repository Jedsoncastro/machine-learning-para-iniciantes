# O modelo é uma peça pequena dentro de um serviço. Aqui o modelo é a
# regra do Capítulo 1; tudo em volta é software comum: validar a entrada,
# montar as colunas, chamar o modelo, registrar e responder.
import inspect
from datetime import date

MODELO = {"versao": "cap01", "coluna": "dias_sem_entrar", "limite": 14.5}
registro = []                                   # o log do serviço


def montar_colunas(pedido: dict, hoje: date) -> dict:
    ultimo = date.fromisoformat(pedido["ultimo_acesso"])
    return {"dias_sem_entrar": (hoje - ultimo).days}


def prever(colunas: dict) -> bool:              # o modelo inteiro
    return colunas[MODELO["coluna"]] > MODELO["limite"]


def avaliar_aluno(pedido: dict, hoje: date) -> dict:
    try:
        colunas = montar_colunas(pedido, hoje)
    except (KeyError, ValueError):
        return {"erro": "ultimo_acesso ausente ou fora do formato AAAA-MM-DD"}
    if colunas["dias_sem_entrar"] < 0:
        return {"erro": "ultimo_acesso está no futuro"}
    avisar = prever(colunas)
    registro.append((pedido["id"], colunas["dias_sem_entrar"], avisar))
    return {"avisar": avisar, "versao_modelo": MODELO["versao"]}


hoje = date(2026, 12, 1)
print(avaliar_aluno({"id": 7, "ultimo_acesso": "2026-11-03"}, hoje))
print(avaliar_aluno({"id": 8, "ultimo_acesso": "2026-11-28"}, hoje))
print(avaliar_aluno({"id": 9, "ultimo_acesso": "28/11/2026"}, hoje))
print(avaliar_aluno({"id": 10, "ultimo_acesso": "2027-01-15"}, hoje))
print("registro:", registro)
linhas_modelo = len(inspect.getsource(prever).splitlines()) + 1  # + MODELO
with open(__file__, encoding="utf-8") as arquivo:
    linhas_total = len(arquivo.read().splitlines())
print(f"linhas do modelo: {linhas_modelo} de {linhas_total} no arquivo")
