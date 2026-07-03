# Dada a tupla:
num = (5, 2, 8, 2, 9, 2, 5, 7, 8, 5)

# Imprima a quantidade de vezes que o numero 2 aparece na tupla
print(f"O número 2 aparece {num.count(2)} vezes na tupla.")

# Descubra todos os numeros que aparecem mais de uma vez na tupla e imprima-os
duplicada = {n for n in set(num) if num.count(n) > 1}
for numero in sorted(duplicada):
	print(f"O número {numero} aparece {num.count(numero)} vezes na tupla.")

# Imprima o indice da primeira ocorrencia do numero 5 na tupla
print(f"O índice da primeira ocorrência do número 5 na tupla é: {num.index(5)}")
