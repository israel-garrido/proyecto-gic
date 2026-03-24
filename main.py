# main.py
import sys, os

from modulos.funciones import *
from modulos.gestor_clientes import GestorClientes
from modulos.cliente import Cliente
from modulos.cliente_regular import ClienteRegular
from modulos.cliente_premium import ClientePremium
from modulos.cliente_corporativo import ClienteCorporativo
from modulos.validaciones import *
from modulos.excepciones import *
from modulos.archivos import *

def solicitar_datos():
    while True:
        try:
            nombre = input("Ingrese Nombre Cliente: ").upper()
            validar_no_vacio(nombre, "Nombre")
            break
        except DatoInvalidoError as e:
            print(f"ERROR: {e}")
    
    while True:
        try:
            apellido = input("Ingrese Apellido Cliente: ").upper()
            validar_no_vacio(apellido, "Apellido")
            break
        except DatoInvalidoError as e:
            print(f"ERROR: {e}")

    while True:
        try:
            email = input("Ingrese Email (email@email.com): ")
            validar_email(email)
            break
        except EmailInvalidoError as e:
            print(f"ERROR: {e}")

    while True:
        try:
            telefono = input("Teléfono (912345678): ")
            validar_telefono(telefono)
            break
        except TelefonoInvalidoError as e:
            print(f"Error: {e}")
    
    while True:
        try:
            direccion = input("Dirección: ").upper()
            validar_direccion(direccion)
            break
        except DireccionInvalidaError as e:
            print(f"Error: {e}")

    return nombre, apellido, email, telefono, direccion
   
def mostrar_menu():
    cls()
    print("═"*ANCHO)     
    print("GESTOR INTELIGENTE DE CLIENTES".center(ANCHO))
    print("═"*ANCHO)
    print("1. Agregar Cliente")
    print("2. Listar Clientes")
    print("3. Desactivar Clientes")
    print("4. Exportar Clientes CSV")
    print("5. Generar Reporte Resumen")
    print("6. Salir")
    print()

def main():
    gestor = GestorClientes()
    registrar_log("Inicio de sesión en el sistema GIC")
    
    if cargar_datos_csv(gestor):
        print("Datos cargados correctamente.")
    else:
        print("Error al cargar los datos.")
        print("Presione Enter para continuar...")


    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        try:
            if opcion == '1':
                #agregando clientes                
                while True:
                    cls()
                    print("═"*ANCHO)     
                    print("Agregar Cliente".center(ANCHO))
                    print("═"*ANCHO)
                    print("1. Regular")
                    print("2. Premium")
                    print("3. Corporativo")
                    print("4. Volver al Menú Principal")
                    print()
                    tipo = input("Seleccione la opción: ")

                    if tipo == '4':
                        break

                    if tipo not in ['1', '2', '3']:
                        print("Opción no válida.")
                        input("Presione Enter para continuar...")
                        continue # Vuelve a mostrar el submenú

                    while True:
                        try:
                            rut_buscado = ""
                            while True:
                                cls()
                                print("═"*ANCHO)
                                print("Ingresando datos de Cliente".center(ANCHO))
                                print("═"*ANCHO)
                                rut_buscado = input("Ingrese RUT (12345678-K): ").upper().strip()

                                if rut_buscado == "":
                                    print("\nERROR: El RUT no puede estar vacío.")
                                    input("Presione Enter para intentar de nuevo...")
                                elif not validar_rut(rut_buscado):
                                    print("\nERROR: El RUT ingresado no es válido.")
                                    input("Presione Enter para intentar de nuevo...")
                                else:
                                    break   

                            cliente_encontrado = gestor.buscar_cliente(rut_buscado)
                            if cliente_encontrado != None:
                                cls()
                                print("═"*ANCHO)     
                                print("Cliente ya existe".center(ANCHO))
                                print("═"*ANCHO)                            
                                print(f"{cliente_encontrado.mostrar_info()}")
                                input("Presione una tecla para volver al menú anterior...")
                                break
                            #rut válido, se puede continuar
                            id_cliente = gestor.obtener_id()
                            rut = rut_buscado
                            if tipo == '1':
                                #agregando cliente regular
                                cls()
                                print("═"*ANCHO)     
                                print("Ingresando datos de Cliente Regular".center(ANCHO))
                                print("═"*ANCHO)                        
                                nombre, apellido, email, telefono, direccion = solicitar_datos()
                                nuevo_cliente = ClienteRegular(id_cliente, rut, nombre, apellido, email, telefono, direccion)                        
                            elif tipo == '2':
                                cls()
                                print("═"*ANCHO)     
                                print("Ingresando datos de Cliente Premium".center(ANCHO))
                                print("═"*ANCHO)
                                nombre, apellido, email, telefono, direccion = solicitar_datos()
                                nuevo_cliente = ClientePremium(id_cliente, rut, nombre, apellido, email, telefono, direccion)                        
                            elif tipo == '3':
                                while True:
                                    cls()
                                    print("═"*ANCHO)
                                    print("Ingresando datos de Cliente Corporativo".center(ANCHO))
                                    print("═"*ANCHO)
                                    sucursal_empresa = input("Nombre de la sucursal: ").upper()
                                    try:
                                        validar_sucursal(sucursal_empresa)
                                        nombre, apellido, email, telefono, direccion = solicitar_datos()
                                        nuevo_cliente = ClienteCorporativo(id_cliente, rut, nombre, apellido, email, telefono, direccion,sucursal_empresa)    
                                        break
                                    except ValueError as e:
                                        print(f"Error: {e}")
                                        input("Presione Enter para continuar...")                                                                                                

                            gestor.agregar_cliente(nuevo_cliente)
                            cls()
                            print("═"*ANCHO)     
                            print(f"Nuevo Cliente de la categoría {nuevo_cliente.get_categoria()} registrado.".center(ANCHO))
                            print("═"*ANCHO)
                            print(f"{nuevo_cliente.mostrar_info()}")
                            print("")
                            input("Presione Enter para continuar...")
                            break
                        except DatoInvalidoError as e:
                            print(f"ERROR: {e}")
                            break

            elif opcion == '2':
                cls()
                print("═"*ANCHO)     
                print("Listado de Clientes".center(ANCHO))
                print("═"*ANCHO)
                #listar clientes
                lista = gestor.listar_clientes()
                if not lista:
                    print("No hay clientes registrados.".center(ANCHO))
                else:
                    for c in lista:
                        print(c)
                print()
                input("Presione Enter para continuar...")


            elif opcion == '3':
                cls()
                print("═"*ANCHO)     
                print("Desactivar cliente por RUT".center(ANCHO))
                print("═"*ANCHO)
                rut_buscado = input("Ingrese Rut a buscar: ")
                cliente = gestor.buscar_cliente(rut_buscado)
                if cliente:
                    cls()
                    print("═"*ANCHO)     
                    print("Cliente Encontrado".center(ANCHO))
                    print("═"*ANCHO)
                    print(cliente)
                    print("═"*ANCHO)
                    gestor.desactivar_cliente(cliente)
                else:
                    cls()
                    print("═"*ANCHO)     
                    print("Cliente No Encontrado".center(ANCHO))
                    print("═"*ANCHO) 
                    input("Presione Enter para volver al menú...")
                    raise ClienteNoEncontradoError(f"No se puede eliminar. RUT {rut} no encontrado.")

            elif opcion == '4':
                cls()
                print("═"*ANCHO)     
                print("Exportar base de datos".center(ANCHO))
                print("═"*ANCHO)
                #exportar datos
                print(f"La información será exportada a:")
                print(f"{RUTA_DATOS}\n")
                lista = gestor.listar_clientes()
                if lista:
                    if exportar_csv(lista):
                        print("El archivo 'clientes.csv' generado exitosamente.\n")
                    else:
                        print("Error al generar el archivo.\n")
                else:
                    print("No hay datos para exportar.\n")

                input("Presione Enter para volver al menú principal...")

            elif opcion == '5':
                cls()
                print("═"*ANCHO)     
                print("Generar reporte".center(ANCHO))
                print("═"*ANCHO)
                #generar reporte
                print(f"El reporte será guardado en:")
                print(f"{RUTA_REPORTE}\n")
                lista = gestor.listar_clientes()
                if lista:
                    if generar_reporte_txt(lista):
                        print("El archivo 'reporte.txt' generado exitosamente.\n")
                    else:
                        print("Error al generar el reporte.\n")
                else:
                    print("No hay datos para generar el reporte.\n")
                input("Presione Enter para volver al menú principal...")

            elif opcion == '6':
                print("Saliendo del sistema...")
                registrar_log("Cierre de sesión")
                break
            
            else:
                print("Opción no válida.")
                input("Presione Enter para continuar...")

        except Exception as e:
            print(f"ERROR INESPERADO: {e}")
            registrar_log(f"Error crítico: {e}", "error")

if __name__ == "__main__":
    main()