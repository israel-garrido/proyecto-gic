from modulos.cliente import Cliente

class ClienteRegular(Cliente):    
    def __init__(self, id_cliente, rut, nombre, apellido, email, telefono, direccion):        
        super().__init__(id_cliente, rut, nombre, apellido, email, telefono, direccion, "Regular")

    def mostrar_info(self):
        base = super().mostrar_info()
        ##estado = "Con Deuda" if self.tiene_deuda else "Al día"
        #return f"[REGULAR] {base} | Estado: {estado}"
        return f"{base}"