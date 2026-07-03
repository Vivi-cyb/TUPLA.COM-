Num = (5, 10, 15)
print(Num)

Nome=("João", "Maria", "Pedro")
print(Nome) 
# Tuplas são imutáveis, ou seja, não podem ser alteradas depois de criadas.
# No entanto, é possível acessar os elementos da tupla usando índices.  
print(Num[0])  # Acessa o primeiro elemento da tupla Num
print(Nome[1])  # Acessa o segundo elemento da tupla Nome
# Tuplas também podem conter elementos de tipos diferentes.
Data = (20, "Janeiro", 2023)
print(Data)
# Tuplas podem ser usadas para armazenar dados relacionados, como coordenadas (x, y) ou informações de um produto (nome, preço).
Coordenadas = (10, 20)
Produto = ("Camiseta", 29.99)
print(Coordenadas)
print(Produto)
# Tuplas podem ser usadas para retornar múltiplos valores de uma função.
def calcular(a, b):
    soma = a + b
    produto = a * b
    return soma, produto

# Exemplo de uso da função calcular
s, p = calcular(5, 10)
print(f"Soma: {s}, Produto: {p}")
# Tuplas também podem ser usadas para desempacotar valores.
# Por exemplo, se tivermos uma tupla com três elementos, podemos desempacotá-la em três variáveis.
dados = ("Alice", 30, "Engenheira")
nome, idade, profissao = dados
print(f"Nome: {nome}, Idade: {idade}, Profissão: {profissao}")
# Tuplas são frequentemente usadas para repre
#entar dados que não devem ser modificados, como coordenadas geográficas, datas ou informações
#    de configuração.
# Em resumo, as tuplas são uma estrutura de dados útil para armazenar coleções de elementos imutáveis e podem ser usadas em diversas situações onde a imutabilidade é desejada.
cor=('vermelho', 'verde', 'azul', 'amarelo')
print(cor[1:4])  # Acessa os elementos do índice 1 ao 3 (exclusivo) da tupla cor
print(cor[3])   # Acessa os elementos do início até o índice 1 (exclusivo) da tupla cor
for index in range(len(cor)):  # Loop para percorrer os índices da tupla cor
    print(cor[index])  # Acessa cada elemento da tupla cor usando um loop

    for c in cor:  # Loop para percorrer os elementos da tupla cor
        print(c)  # Acessa cada elemento da tupla cor usando um loop
        for i, c in enumerate(cor):  # Loop para percorrer os índices e elementos da tupla cor
            print(f"Índice: {i}, Cor: {c}")  # Acessa cada elemento da tupla cor com seu índice usando um loop  

            print(type(cor))  # Imprime o tipo da variável cor, que é uma tupla

            num=(10,20,55,40,60,7,8,60,10,20,30,40,50,60,70,80,90,100)
            print(num.count(60))  # Conta quantas vezes o valor 60 aparece na tupla num
            print(num.index(40))  # Retorna o índice da primeira ocorrência do valor 40 na tupla num

            viviane = ("Viviane",)  # Tupla com um único elemento (note a vírgula após "Viviane")
            print (type(viviane))  # Imprime a tupla vivianeSS