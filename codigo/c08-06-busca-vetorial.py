# Busca por significado na central de ajuda da Trilha.
# Os embeddings são INVENTADOS, com só 3 números: quanto o texto fala de
# (pagamento, conteúdo dos cursos, acesso à conta). Os reais têm centenas.
import math

artigos = {
    "Como cancelar a assinatura":        (0.90, 0.10, 0.20),
    "Trocar o cartão de crédito":        (0.95, 0.00, 0.10),
    "Reembolso do plano anual":          (0.90, 0.10, 0.00),
    "Esqueci minha senha":               (0.05, 0.00, 0.95),
    "Entrar pelo celular":               (0.00, 0.10, 0.90),
    "Certificado do curso de Python":    (0.10, 0.90, 0.10),
}
pergunta = "quero parar de pagar"
vetor_pergunta = (0.85, 0.05, 0.15)      # o que um modelo de embedding daria

def cosseno(a, b):                       # 1 = mesma direção, 0 = nada a ver
    produto = sum(x * y for x, y in zip(a, b))
    return produto / (math.hypot(*a) * math.hypot(*b))

def palavras_em_comum(a, b):             # a busca "por palavra", para comparar
    return len(set(a.lower().split()) & set(b.lower().split()))

notas = []
comparacoes = 0
for titulo, vetor in artigos.items():    # busca EXATA: compara com todos
    notas.append((cosseno(vetor_pergunta, vetor), titulo))
    comparacoes += 1
for nota, titulo in sorted(notas, reverse=True)[:4]:
    print(f"{nota:.3f}  {titulo:32} palavras em comum: "
          f"{palavras_em_comum(pergunta, titulo)}")
print(f"comparações feitas: {comparacoes} de {len(artigos)} artigos")
