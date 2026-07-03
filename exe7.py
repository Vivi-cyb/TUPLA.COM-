produtos = (
    ("Notebook", 4500),
    ("Mouse", 120),
    ("Monitor", 1300),
    ("Teclado", 250),
    ("Impressora", 900)
)

# Transformando a tupla em lista para permitir trocas
lista = list(produtos)

# Ordenação manual (Selection Sort)
for i in range(len(lista)):

    maior = i

    for j in range(i + 1, len(lista)):

        if lista[j][1] > lista[maior][1]:
            maior = j

    lista[i], lista[maior] = lista[maior], lista[i]

print("Ranking dos produtos:")

for i in range(len(lista)):
    print(f"{i+1}º - {lista[i][0]} - R$ {lista[i][1]}")