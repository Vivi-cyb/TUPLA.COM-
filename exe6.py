numeros = (5, 2, 8, 2, 9, 2, 5, 7, 8, 5)

ja_mostrados = ()

for numero in numeros:

    if numero not in ja_mostrados:

        quantidade = numeros.count(numero)

        if quantidade > 1:
            print(numero, "aparece", quantidade, "vezes")

        ja_mostrados += (numero,)