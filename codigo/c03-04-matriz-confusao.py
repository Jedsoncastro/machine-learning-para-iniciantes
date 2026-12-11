# Matriz de confusão: ONDE cada regra acerta e erra, nos 400 alunos da prova.
from trilha import carregar_alunos, separar_treino_prova

treino, prova = separar_treino_prova(carregar_alunos())

def avaliar(titulo, prever):
    acertos = sum(1 for a in prova if prever(a) == 1 and a["cancelou"] == 1)
    alarmes = sum(1 for a in prova if prever(a) == 1 and a["cancelou"] == 0)
    perdidos = sum(1 for a in prova if prever(a) == 0 and a["cancelou"] == 1)
    quietos = sum(1 for a in prova if prever(a) == 0 and a["cancelou"] == 0)
    print(titulo)
    print("                   palpite cancela  palpite fica")
    print(f"  cancelou de fato  {acertos:>6} acertos  {perdidos:>4} perdidos")
    print(f"  ficou de fato     {alarmes:>6} alarmes  {quietos:>4}")
    print(f"  acurácia {(acertos + quietos) / len(prova):.2%}"
          f" | precisão {acertos / (acertos + alarmes):.1%}"
          f" | recall {acertos / (acertos + perdidos):.1%}")

# 51.5 veio do código c03-03 (melhor acurácia no treino de 1.600 alunos).
avaliar("Regra A: dias_sem_entrar > 51.5", lambda a: a["dias_sem_entrar"] > 51.5)
# 14.5 veio do Capítulo 1 (16 alunos da turma pequena).
avaliar("Regra B: dias_sem_entrar > 14.5", lambda a: a["dias_sem_entrar"] > 14.5)
