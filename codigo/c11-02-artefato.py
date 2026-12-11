# O modelo como ARTEFATO: treina na base de treino, grava um arquivo JSON
# com versão, impressão digital (hash) dos dados e resultado na prova, e
# carrega de volta. O arquivo vai para uma pasta temporária e some no fim.
import hashlib, json, tempfile
from pathlib import Path
from trilha import carregar_alunos, separar_treino_prova

# Custo combinado: perder um aluno pesa 4; um aviso à toa pesa 1. São os
# 4 alarmes por acerto que a precisão mínima de 20% (Cap. 3) já aceitava.
PERDIDO, ALARME = 4, 1

treino, prova = separar_treino_prova(carregar_alunos())


def custo(linhas, limite):
    perdidos = sum(a["cancelou"] and a["dias_sem_entrar"] <= limite
                   for a in linhas)
    falsos = sum(not a["cancelou"] and a["dias_sem_entrar"] > limite
                 for a in linhas)
    return PERDIDO * perdidos + ALARME * falsos


def impressao_digital(linhas):
    texto = json.dumps(sorted(linhas, key=lambda a: a["id"]), sort_keys=True)
    return hashlib.sha256(texto.encode()).hexdigest()[:12]


dias = sorted({a["dias_sem_entrar"] for a in treino})
limites = [(dias[i] + dias[i + 1]) / 2 for i in range(len(dias) - 1)]
melhor = min(limites, key=lambda L: custo(treino, L))

modelo = {"versao": "2026.12.1", "algoritmo": "limite_unico",
          "coluna": "dias_sem_entrar", "limite": melhor,
          "custos": {"perdido": PERDIDO, "alarme_falso": ALARME},
          "linhas_de_treino": len(treino),
          "hash_dos_dados": impressao_digital(treino),
          "custo_na_prova": custo(prova, melhor)}

with tempfile.TemporaryDirectory() as pasta:
    arquivo = Path(pasta) / f"modelo-{modelo['versao']}.json"
    arquivo.write_text(json.dumps(modelo, indent=2), encoding="utf-8")
    carregado = json.loads(arquivo.read_text(encoding="utf-8"))
    print(arquivo.name, "->", arquivo.stat().st_size, "bytes")

print("limite aprendido:", carregado["limite"],
      "| custo na prova:", carregado["custo_na_prova"])
print("hash dos dados:  ", carregado["hash_dos_dados"])
print("igual ao original?", carregado == modelo)
mexido = [dict(a) for a in treino]
mexido[0]["horas_mes"] += 0.1                   # um décimo de hora a mais
print("hash com 1 valor mexido:", impressao_digital(mexido))
