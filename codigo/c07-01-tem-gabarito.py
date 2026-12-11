# As quatro perguntas da Trilha: em quais a base traz a resposta certa?
from trilha import carregar_alunos, carregar_logins

alunos = carregar_alunos()
logins = carregar_logins()
visiveis = [c for c in alunos[0] if c != "perfil_real"]   # o que a equipe vê

print("Colunas que a equipe vê:", ", ".join(visiveis))
cancelaram = sum(a["cancelou"] for a in alunos)
print(f"Quem vai cancelar?      gabarito: cancelou "
      f"({cancelaram} de {len(alunos)} marcados como 1)")
print(f"Quantas horas no mês?   gabarito: horas_prox_mes "
      f"(de {min(a['horas_prox_mes'] for a in alunos)} a "
      f"{max(a['horas_prox_mes'] for a in alunos)} h)")
tem_perfil = any("perfil" in c for c in visiveis)
print(f"Que perfis existem?     gabarito: nenhum (coluna de perfil? {tem_perfil})")
invasoes = sum(x["invasao"] for x in logins)
print(f"Login invadido?         gabarito: invasao "
      f"({invasoes} de {len(logins)}, raro)")
