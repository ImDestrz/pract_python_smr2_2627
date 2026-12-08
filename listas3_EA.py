
numeros = [4, 7, 2, 4, 9, 4, 5, 7, 4, 1]

buscar = int(input("Introduce el número que quieres buscar: "))

cantidad = numeros.count(buscar)

posiciones = []

for i in range(len(numeros)):
    if numeros[i] == buscar:
        posiciones.append(i)

print("Lista:", numeros)
print("El número aparece", cantidad, "veces.")
print("Posiciones donde aparece:", posiciones)
