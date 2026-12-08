
numeros = []

cantidad = int(input("¿Cuántos números quieres introducir? "))

for i in range(cantidad):
    numero = int(input("Introduce un número: "))
    numeros.append(numero)

print("Lista original:", numeros)

numeros.sort()
print("De menor a mayor:", numeros)

numeros.reverse()
print("De mayor a menor:", numeros)
