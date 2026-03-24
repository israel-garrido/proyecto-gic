import os
ANCHO = 60

def cls():
    os.system('cls' if os.name == 'nt' else 'clear')

def validar_numero_opcion(mensaje, min, max):

    while True:
        try:
            opcion = int(input(mensaje))

            if opcion >= min and opcion <= max:
                return opcion
            else:
                print("Opción inválida. Intente de nuevo")

        except ValueError:
            print("Opción inválida. Intente de nuevo.")

def mensaje_continuar():
    input("Presione Enter para continuar...")