
estudiantes = {}

while True:
    print("\n--- SISTEMA DE GESTION DE ESTUDIANTES ---")
    print("1. Registrar estudiante")
    print("2. Consultar estudiantes")
    print("3. Actualizar estudiante")
    print("4. Eliminar estudiante")
    print("5. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        codigo = input("Codigo del estudiante: ")
        if codigo in estudiantes:
            print("El codigo ya existe.")
        else:
            nombre = input("Nombre del estudiante: ")
            carrera = input("Carrera: ")
            estudiantes[codigo] = [nombre, carrera]
            print("Estudiante registrado correctamente.")

    elif opcion == "2":
        if not estudiantes:
            print("No hay estudiantes registrados.")
        else:
            for codigo, datos in estudiantes.items():
                print(codigo, "-", datos[0], "-", datos[1])

    elif opcion == "3":
        codigo = input("Codigo del estudiante: ")
        if codigo in estudiantes:
            nombre = input("Nuevo nombre: ")
            carrera = input("Nueva carrera: ")
            estudiantes[codigo] = [nombre, carrera]
            print("Datos actualizados correctamente.")
        else:
            print("Estudiante no encontrado.")

    elif opcion == "4":
        codigo = input("Codigo del estudiante: ")
        if codigo in estudiantes:
            del estudiantes[codigo]
            print("Estudiante eliminado correctamente.")
        else:
            print("Estudiante no encontrado.")

    elif opcion == "5":
        print("Gracias por utilizar el sistema.")
        break

    else:
        print("Opcion incorrecta.")
