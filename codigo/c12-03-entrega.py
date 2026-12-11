# Projeto Trilha, etapas 6 a 9 (solução de referência): treinar de novo o
# modelo B do c12-02, gravá-lo como artefato, testar, servir numa função e
# monitorar. O arquivo vai para uma pasta temporária, que some no fim.
import hashlib, json, random, tempfile
from pathlib import Path
from trilha import carregar_alunos, separar_treino_prova

treino, prova = separar_treino_prova(carregar_alunos())


def faixa(dias: int) -> str:
    return "0-7" if dias <= 7 else "8-20" if dias <= 20 else (
        "21-40" if dias <= 40 else "41+")


def treinar(linhas):
    """Modelo B: grupos (plano, faixa) em que avisar sai mais barato."""
    cont = {}
    for a in linhas:
        g = (a["plano"], faixa(a["dias_sem_entrar"]))
        n, c = cont.get(g, (0, 0))
        cont[g] = (n + 1, c + a["cancelou"])
    # avisar um grupo custa 1 por aluno que fica; não avisar, 4 por quem sai
    return sorted([list(g) for g, (n, c) in cont.items() if (n - c) < 4 * c])


# Etapa 6. Artefato: o que foi aprendido, mais versão e impressão digital.
dados = json.dumps(sorted(treino, key=lambda a: a["id"]), sort_keys=True)
artefato = {"versao": "2026.12.2", "algoritmo": "tabela_por_grupo",
            "avisar": treinar(treino),
            "hash_dos_dados": hashlib.sha256(dados.encode()).hexdigest()[:12]}
with tempfile.TemporaryDirectory() as pasta:
    arquivo = Path(pasta) / f"modelo-{artefato['versao']}.json"
    arquivo.write_text(json.dumps(artefato), encoding="utf-8")
    modelo = json.loads(arquivo.read_text(encoding="utf-8"))
print("artefato", modelo["versao"], "| dados", modelo["hash_dos_dados"],
      "| avisar:", modelo["avisar"])


# Etapa 8. Servir: a função só conhece o artefato, não o treino.
def servir(aluno: dict) -> dict:
    dias = aluno.get("dias_sem_entrar")
    if aluno.get("plano") not in ("mensal", "anual"):
        return {"erro": "plano inválido"}
    if not isinstance(dias, int) or dias < 0:
        return {"erro": "dias_sem_entrar inválido"}
    grupo = [aluno["plano"], faixa(dias)]
    return {"avisar": grupo in modelo["avisar"], "versao": modelo["versao"]}


# Etapa 7. Testes e porta de qualidade (critério do Capítulo 3).
assert faixa(7) == "0-7" and faixa(8) == "8-20" and faixa(41) == "41+"
assert all(isinstance(servir(a)["avisar"], bool) for a in prova)
assert "erro" in servir({"plano": "mensal", "dias_sem_entrar": -3})
avisos = [a for a in prova if servir(a)["avisar"]]
achados = sum(a["cancelou"] for a in avisos)
recall = achados / sum(a["cancelou"] for a in prova)
precisao = achados / len(avisos)
assert recall >= 0.50 and precisao >= 0.20, "porta de qualidade fechada"
print(f"testes ok | porta aberta: recall {recall:.0%}, precisão {precisao:.0%}")
print(servir({"id": 1, "plano": "mensal", "dias_sem_entrar": 30}))
print(servir({"id": 2, "plano": "anual", "dias_sem_entrar": 30}))

# Etapa 9. Monitorar: fração avisada no treino x num julho com férias.
sorteio = random.Random(7)
julho = [dict(a, dias_sem_entrar=a["dias_sem_entrar"] + 15)
         if sorteio.random() < 0.5 else a for a in prova]
base = sum(servir(a)["avisar"] for a in treino) / len(treino)
for nome, linhas in (("dezembro", prova), ("julho", julho)):
    fracao = sum(servir(a)["avisar"] for a in linhas) / len(linhas)
    alerta = "ALERTA" if fracao > 1.5 * base else "ok"
    print(f"{nome}: {fracao:.0%} avisados (treino: {base:.0%}) -> {alerta}")
