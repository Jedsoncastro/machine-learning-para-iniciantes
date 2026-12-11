# Função: um bloco com nome, que recebe entradas e devolve uma saída.

def media(numeros):                  # "def" cria a função; numeros é o PARÂMETRO
    total = sum(numeros)             # soma todos os itens da lista
    return total / len(numeros)      # "return" devolve o resultado a quem chamou

horas = [1.1, 26.8, 0.0, 15.0]       # horas_mes de 4 alunos do treino
resultado = media(horas)             # CHAMAR a função, entregando o ARGUMENTO
print("Média de horas:", resultado)
print("Arredondada:", round(resultado, 1))
print("Outra chamada:", media([10, 20, 30]))   # a mesma função, outra entrada
