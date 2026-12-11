# O critério de aceitação vem PRIMEIRO, escrito antes de olhar qualquer nota.
from trilha import carregar_alunos, separar_treino_prova

# Combinado com a equipe da Trilha (a mensagem de apoio custa pouco):
RECALL_MINIMO = 0.50     # achar pelo menos metade de quem vai cancelar
PRECISAO_MINIMA = 0.20   # pelo menos 1 em cada 5 alertas deve estar certo

treino, prova = separar_treino_prova(carregar_alunos())

CANDIDATOS = {
    "ninguém cancela": lambda a: False,
    "regra A (dias > 51.5)": lambda a: a["dias_sem_entrar"] > 51.5,
    "regra B (dias > 14.5)": lambda a: a["dias_sem_entrar"] > 14.5,
    "heurística (horas < 5)": lambda a: a["horas_mes"] < 5,   # do Capítulo 1
}

print("candidato               precisão  recall  decisão")
for nome, alerta in CANDIDATOS.items():
    acertos = sum(1 for a in prova if alerta(a) and a["cancelou"] == 1)
    alertas = sum(1 for a in prova if alerta(a))
    cancelaram = sum(a["cancelou"] for a in prova)
    precisao = acertos / alertas if alertas else 0.0   # sem alerta, sem acerto
    recall = acertos / cancelaram
    passou = recall >= RECALL_MINIMO and precisao >= PRECISAO_MINIMA
    print(f"{nome:<23} {precisao:>8.1%} {recall:>7.1%}  "
          f"{'aceito' if passou else 'recusado'}")
