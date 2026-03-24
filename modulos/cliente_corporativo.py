# modulos/cliente_corporativo.py
from modulos.cliente import Cliente

class ClienteCorporativo(Cliente):
    def __init__(self, id_cliente, rut, nombre, apellido, email, telefono, direccion,sucursal):        
        super().__init__(id_cliente, rut, nombre, apellido, email, telefono, direccion, "Corporativo")
        self.__descuento = 0
        self.__sucursal = sucursal

    def set_sucursal(self, sucursal):
        self.__sucursal = sucursal
    
    def get_sucursal(self):
        return self.__sucursal
    
    def beneficio_exclusivo(self, descuento = 0.4):
        self.__descuento = descuento
        print(f"Descuento del {100*descuento:.1f}% activado!")

    def mostrar_info(self):
        return (f"Información del cliente: {self.get_id_cliente()}\n"
                f"Categoria: {self.get_categoria()}\n"
                f"Sucursal: {self.__sucursal}\n"
                f"Nombre: {self.get_nombre()} {self.get_apellido()}\n"
                f"Rut: {self.get_rut()}\n"
                f"Email: {self.get_email()}\n"
                f"Teléfono: {self.get_telefono()}\n"
                f"Dirección: {self.get_direccion()}\n"
                f"Estado: {self.get_activo()}\n")
