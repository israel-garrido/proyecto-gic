# modulos/cliente.py

class Cliente:
    def __init__(self, id_cliente, rut, nombre, apellido, email, telefono, direccion, categoria):
        self.__id_cliente = id_cliente
        self.__rut = rut
        self.__nombre = nombre
        self.__apellido = apellido
        self.__email = email
        self.__telefono = telefono
        self.__direccion = direccion
        self.__categoria = categoria
        self.__activo = True

    # Getters
    def get_id_cliente(self):
        return self.__id_cliente
    
    def get_rut(self):
        return self.__rut
    
    def get_nombre(self):
        return self.__nombre
    
    def get_apellido(self):
        return self.__apellido
    
    def get_email(self):
        return self.__email
    
    def get_telefono(self):
        return self.__telefono
    
    def get_direccion(self):
        return self.__direccion
       
    def get_activo_ori(self):
        return self.__activo
        
    def get_activo(self):
        if self.__activo:
            return "Activo"
        else:
            return "Inactivo"
    
    def get_categoria(self):
        return self.__categoria

    # Setters
    def set_rut(self, rut):
        self.__rut = rut

    def set_nombre(self, nombre):
        self.__nombre = nombre
        
    def set_apellido(self, apellido):
        self.__apellido = apellido
    
    def set_email(self, email):
        self.__email = email
    
    def set_telefono(self, telefono):
        self.__telefono = telefono

    def set_direccion(self, direccion):
        self.__direccion = direccion

    def set_activo(self, activo):
        self.__activo = activo

    def set_categoria(self, categoria):
        self.__categoria = categoria        

    def beneficio_exclusivo(self, descuento = 0):
        pass

    def mostrar_info(self):
        return (f"Información del cliente: {self.__id_cliente}\n"                
                f"Categoria: {self.__categoria}\n"
                f"Nombre: {self.__nombre} {self.__apellido}\n"
                f"Rut: {self.__rut}\n"
                f"Email: {self.__email}\n"
                f"Teléfono: {self.__telefono}\n"
                f"Dirección: {self.__direccion}\n"
                f"Estado: {self.get_activo()}\n")

    def __str__(self):
        return self.mostrar_info()