
contactos = {}

opcion = 0

while opcion != 5:
    print("\n--- AGENDA DE CONTACTOS ---")
    print("1. Añadir contacto")
    print("2. Buscar contacto")
    print("3. Borrar contacto")
    print("4. Listar contactos")
    print("5. Salir")

    opcion = int(input("Selecciona una opción: "))

    if opcion == 1:
        nombre = input("Introduce el nombre: ")
        telefono = input("Introduce el teléfono: ")
        contactos[nombre] = telefono

    elif opcion == 2:
        nombre = input("Nombre que quieres buscar: ")

        if nombre in contactos:
            print("Teléfono:", contactos[nombre])
        else:
            print("El contacto no existe.")

    elif opcion == 3:
        nombre = input("Nombre que quieres borrar: ")

        if nombre in contactos:
            contactos.pop(nombre)
            print("Contacto eliminado.")
        else:
            print("El contacto no existe.")

    elif opcion == 4:
        print("Agenda de contactos:")

        for nombre in contactos:
            print(nombre, contactos[nombre])

    elif opcion == 5:
        print("Saliendo de la agenda.")

    else:
        print("Opción no válida.")
