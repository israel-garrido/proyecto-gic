# modulos/validaciones.py
import re
from modulos.excepciones import *#EmailInvalidoError, DatoInvalidoError, *

def validar_email(email):
    
    patron = r'^[\w\.-]+@[\w\.-]+\.\w{2,}+$'
    if not re.match(patron, email):
        raise EmailInvalidoError(f"El email '{email}' no tiene un formato válido.")
    return True

def validar_no_vacio(texto, nombre_campo):
    '''Valida que un campo de texto no esté vacío.'''
    if not texto or len(texto.strip()) == 0:
        raise DatoInvalidoError(f"El campo '{nombre_campo}' no puede estar vacío.")
    return True

def validar_telefono(telefono):
    patron = r"^9\d{8}$"

    if not re.match(patron, telefono):
        raise TelefonoInvalidoError(f"El teléfono '{telefono}' no tiene el largo de 8 dígitos.")
    return True

def validar_telefono(telefono):
    # Debe ser numérico, largo 9 y empezar con 9
    if not (telefono.isdigit() and len(telefono) == 9 and telefono.startswith('9')):
        raise TelefonoInvalidoError("El teléfono debe ser numérico, de 9 dígitos y empezar con 9.")
    return True

def validar_direccion(direccion):
    limite=5
    if not direccion or len(direccion.strip()) < limite:
        raise DireccionInvalidaError(f"La dirección '{direccion}' debe tener al menos {limite} caracteres.")
    return True

def validar_sucursal(sucursal):
    limite=3
    if not sucursal or (len(sucursal.strip())) < limite:
        raise ValueError(f"La sucursal debe tener al menos {limite} caracteres.")
    return True

def validar_id(id, clientes):
    for item in clientes:
        if item.get_id_cliente() == id:
            raise ClienteExistenteError("Id Cliente ya exise.")
    return True

def validar_rut(rut):
    rut_limpio = rut.replace(".", "").replace("-", "").replace(" ", "").replace(",", "")    
    
    # 1. Limpiar RUT: quitar puntos, guion y convertir a mayúsculas
    rut_limpio = re.sub(r'[^0-9kK]', '', rut)
    # 2. Filtro de largo: Solo acepta 8 o 9 caracteres
    if len(rut_limpio) not in [8, 9]:
        return False
    if len(rut_limpio) < 2:
        return False    
    cuerpo = rut_limpio[:-1]
    dv_ingresado = rut_limpio[-1].upper()    
    # 2. Calcular dígito verificador
    suma = 0
    multiplicador = 2    
    # Invertir cuerpo y multiplicar por serie 2-7
    for i in reversed(range(len(cuerpo))):
        suma += int(cuerpo[i]) * multiplicador
        multiplicador = multiplicador + 1 if multiplicador < 7 else 2        
    dv_calculado = 11 - (suma % 11)    
    # Ajustar DV final
    if dv_calculado == 11:
        dv_final = '0'
    elif dv_calculado == 10:
        dv_final = 'K'
    else:
        dv_final = str(dv_calculado)        
    # 3. Comparar
    return dv_final == dv_ingresado
