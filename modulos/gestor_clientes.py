# modulos/gestor_clientes.py
from modulos.excepciones import ClienteExistenteError, ClienteNoEncontradoError
from modulos.archivos import registrar_log

class GestorClientes:
    def __init__(self):
        self.clientes = []

    def obtener_id(self):
        if not self.clientes:
            return 1        
        ids_existentes = [c.get_id_cliente() for c in self.clientes]
        return max(ids_existentes) + 1

    def agregar_cliente(self, obj_cliente):
        '''Agrega un cliente a la lista validando que no exista el rut.'''
        for c in self.clientes:
            if c.get_rut() == obj_cliente.get_rut():
                raise ClienteExistenteError(f"El cliente con rut {obj_cliente.get_rut()} ya existe.")
        
        self.clientes.append(obj_cliente)
        registrar_log(f"Cliente {obj_cliente.get_categoria()} agregado: {obj_cliente.get_rut()} - {obj_cliente.get_nombre()} {obj_cliente.get_apellido()}")

    def buscar_cliente(self, rut):
        '''Busca un cliente por rut.'''
        for c in self.clientes:
            if c.get_rut() == rut:
                return c
        return None

    def eliminar_cliente(self, rut):
        '''Elimina un cliente por DNI.'''
        cliente = self.buscar_cliente(rut)
        if cliente:
            self.clientes.remove(cliente)
            registrar_log(f"Cliente desactivado: {rut}")
            return True
        else:
            raise ClienteNoEncontradoError(f"No se puede eliminar. RUT {rut} no encontrado.")
    
    def desactivar_cliente(self, cliente):
        rut = cliente.get_rut()
        # Buscamos por RUT (asegúrate de que buscar_cliente ya busque por RUT como vimos antes)
        print("Esta seguro de desactivar al cliente?")
        print("1. Desactivar")
        print("2. Cancelar")
        opcion = input("Seleccione una opción: ")
        while opcion not in ['1', '2']:
            print("Opción no válida. Intente de nuevo.")
            opcion = input("Seleccione una opción: ")            
        if opcion == '1':
            # Desactivar el cliente
            cliente.set_activo(False)
            registrar_log(f"Cliente desactivado: {rut}")
            print(f"Cliente con RUT {rut} ha sido desactivado exitosamente.")
            print("Presione Enter para continuar...")
            return True
        else:
            print("Operación abortada.")
            input("Presione Enter para continuar...")
            return False

    def listar_clientes(self):
        '''Devuelve la lista completa.'''
        return self.clientes