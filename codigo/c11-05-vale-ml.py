# Quando NÃO usar machine learning: as perguntas do fluxograma da Parte
# 11.5 viram uma função. Os quatro pedidos são situações da Trilha.
def decidir(pedido: dict) -> str:
    if pedido["regra_conhecida"]:
        return "não: escreva o if (KISS)"
    if not pedido["exemplos_com_resposta"]:
        return "ainda não: comece com uma regra simples e junte dados"
    if pedido["erro_caro"] and not pedido["da_para_explicar"]:
        return "cuidado: modelo explicável e uma pessoa revisando"
    return "sim: candidato a ML, comparando com a linha de base"


pedidos = {
    "bloquear acesso com a assinatura vencida": dict(
        regra_conhecida=True, exemplos_com_resposta=True,
        erro_caro=False, da_para_explicar=True),
    "recomendar o curso novo, lançado ontem": dict(
        regra_conhecida=False, exemplos_com_resposta=False,
        erro_caro=False, da_para_explicar=True),
    "suspender a conta por suspeita de invasão": dict(
        regra_conhecida=False, exemplos_com_resposta=True,
        erro_caro=True, da_para_explicar=False),
    "avisar quem tem risco de cancelar": dict(
        regra_conhecida=False, exemplos_com_resposta=True,
        erro_caro=False, da_para_explicar=True),
}
for nome, respostas in pedidos.items():
    print(f"{nome}\n   -> {decidir(respostas)}")
