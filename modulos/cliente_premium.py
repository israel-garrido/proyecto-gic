from modulos.cliente import Cliente

class ClientePremium(Cliente):
    def __init__(self, id_cliente, rut, nombre, apellido, email, telefono, direccion):        
        super().__init__(id_cliente, rut, nombre, apellido, email, telefono, direccion, "Premium")
        self.__descuento = 0
        self.__puntos_acumulados = 0

    def set_puntos_acumulados(self, puntos):
        self.__puntos_acumulados = puntos
    
    def get_puntos_acumulados(self):
        return self.__puntos_acumulados
    
    def beneficio_exclusivo(self, descuento = 0.2):
        self.__descuento = descuento
        print(f"Descuento del {100*descuento:.1f}% activado!")

    def mostrar_info(self):
        base = super().mostrar_info()
        return (f"{base}"
                f"Puntos acumulados: {self.__puntos_acumulados}\n")

    
    def __str__(self):
        return self.mostrar_info()