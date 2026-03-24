# modulos/archivos.py
import csv
import logging
import os
from modulos.cliente_regular import ClienteRegular
from modulos.cliente_premium import ClientePremium
from modulos.cliente_corporativo import ClienteCorporativo

#rutas
#ruta base
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

#rutas diferenciadas
RUTA_LOGS = os.path.join(BASE_DIR, 'logs', 'app.log')
RUTA_DATOS = os.path.join(BASE_DIR, 'datos', 'clientes.csv')
RUTA_REPORTE = os.path.join(BASE_DIR, 'reportes', 'reporte.txt')



# Configuración del Log
logging.basicConfig(
    filename=RUTA_LOGS,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

def registrar_log(mensaje, nivel="info"):
    '''Registra eventos en el archivo app.log.'''
    if nivel == "info":
        logging.info(mensaje)
    elif nivel == "error":
        logging.error(mensaje)
    elif nivel == "warning":
        logging.warning(mensaje)

def exportar_csv(lista_clientes, ruta=RUTA_DATOS):
    '''Exporta la lista de clientes a un archivo CSV.'''
    try:
        '''Validar que la carpeta exista'''
        os.makedirs(os.path.dirname(ruta), exist_ok=True)

        with open(ruta, mode='w', newline='', encoding='utf-8') as archivo:
            escritor = csv.writer(archivo)
            
            escritor.writerow(['id_cliente', 'rut', 'nombre', 'apellido', 'email', 'telefono', 'direccion', 'categoria', 'estado', 'extra'])
            
            for c in lista_clientes:
                tipo = c.get_categoria() 
                extra = "N/A" 
                
                # Validación del campo extra
                if tipo == 'Corporativo':
                    extra = c.get_sucursal() 
                elif tipo == 'Premium':
                    extra = c.get_puntos_acumulados() 
                    pass
                
                escritor.writerow([
                    c.get_id_cliente(),
                    c.get_rut(),
                    c.get_nombre(),
                    c.get_apellido(),
                    c.get_email(),
                    c.get_telefono(),
                    c.get_direccion(), 
                    tipo,
                    c.get_activo_ori(), 
                    extra
                ])
        registrar_log(f"Datos exportados correctamente a {ruta}")
        return True
    
    except Exception as e:
        registrar_log(f"Error al exportar CSV: {str(e)}", "error")
        print(f"Error exportando: {e}")
        return False

def generar_reporte_txt(lista_clientes, ruta=RUTA_REPORTE):
    '''Generar reporte.'''
    os.makedirs(os.path.dirname(ruta), exist_ok=True)

    try:
        total = len(lista_clientes)
        regulares = sum(1 for c in lista_clientes if c.__class__.__name__ == 'ClienteRegular')
        premium = sum(1 for c in lista_clientes if c.__class__.__name__ == 'ClientePremium')
        corporativos = sum(1 for c in lista_clientes if c.__class__.__name__ == 'ClienteCorporativo')

        with open(ruta, 'w', encoding='utf-8') as archivo:
            archivo.write("=== REPORTE DE GESTIÓN DE CLIENTES ===\n")
            archivo.write(f"Total de Clientes: {total}\n")
            archivo.write(f"Clientes Regulares: {regulares}\n")
            archivo.write(f"Clientes Premium: {premium}\n")
            archivo.write(f"Clientes Corporativos: {corporativos}\n")
        
        registrar_log(f"Reporte generado en {ruta}")
        return True
    except Exception as e:
        registrar_log(f"Error generando reporte: {str(e)}", "error")
        return False

def cargar_datos_csv(gestor, ruta=RUTA_DATOS):
    '''Cargar el archivo clientes.csv en el gestor.'''
    
    if not os.path.exists(ruta):
        return False

    try:
        with open(ruta, mode='r', encoding='utf-8') as archivo:
            lector = csv.reader(archivo)
            next(lector)
            count = 0
            for fila in lector:
                if len(fila) < 10: continue                 
                # Mapeo de índices actualizado:
                id_cliente = int(fila[0])
                rut = fila[1]
                nombre = fila[2]
                apellido = fila[3]
                email = fila[4]
                telefono = fila[5]
                direccion = fila[6]
                categoria = fila[7]
                estado = fila[8]
                extra = fila[9]

                cliente = None

                # Instanciamos usando los datos reales
                if categoria == 'Regular':
                    cliente = ClienteRegular(id_cliente, rut, nombre, apellido, email, telefono, direccion)
                
                elif categoria == 'Premium':
                    cliente = ClientePremium(id_cliente, rut, nombre, apellido, email, telefono, direccion)
                
                elif categoria == 'Corporativo':
                    cliente = ClienteCorporativo(id_cliente, rut, nombre, apellido, email, telefono, direccion, sucursal=extra)

                if cliente:
                    # Restaurar estado (True/False) 
                    es_activo = False
                    if (estado == 'True'):
                        es_activo = True 
                    
                    cliente.set_activo(es_activo)
                    
                    gestor.clientes.append(cliente)
                    count += 1

            registrar_log(f"Se cargaron {count} clientes desde el CSV.")
            return True
            

    except Exception as e:
        registrar_log(f"Error crítico al importar CSV: {e}", "error")
        return False
        