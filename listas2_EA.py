
numeros = [12, 7, 5, 8, 10, 3, 15, 20, 4, 9]

pares = []
impares = []

for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

print("Lista original:", numeros)
print("Números pares:", pares)
print("Números impares:", impares)
