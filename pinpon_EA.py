
# Recorremos los números del 1 al 201 con un solo bucle (Inicia en 1 y termina en 201)
for c in range(1, 202):

    # Comprobamos si es divisible entre 15
    # Esto significa que también es divisible entre 3 y 5
    if c % 15 == 0:
        print("pinpon")

    # Comprobamos si es divisible entre 3
    elif c % 3 == 0:
        print("pin")

    # Comprobamos si es divisible entre 5
    elif c % 5 == 0:
        print("pon")

    # Si no cumple ninguna condición, mostramos el número
    else:
        print(c)



# RESUMEN:

# He optimizado el programa utilizando un solo bucle
# para recorrer los números del 1 al 201, en lugar de
# utilizar dos bucles diferentes. También he cambiado
# la comprobación de divisibilidad entre 3 y 5 por una
# sola comprobación entre 15, porque es un múltiplo
# común de ambos números. Con estos cambios consigo
# reducir algunas operaciones, evitar repetir código
# y hacer que el programa sea más sencillo de entender.
#--------------------------------------------------------
# He utilizado el 15 porque es el resultado de multiplicar 3 por 5 y es divisible entre ambos números.