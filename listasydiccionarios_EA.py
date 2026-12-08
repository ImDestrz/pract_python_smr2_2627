nombres = []

# Pedimos cinco nombres
for i in range(5):
    nombre = input("Introduce un nombre: ")
    nombres.append(nombre)

# Creamos un diccionario vacío
longitudes = {}

# Guardamos cada nombre y su número de letras
for nombre in nombres:
    longitudes[nombre] = len(nombre)

print("Nombres y cantidad de letras:")
print(longitudes)