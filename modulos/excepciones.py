# modulos/excepciones.py

class ClienteExistenteError(Exception):
    pass

class ClienteNoEncontradoError(Exception):
    pass

class EmailInvalidoError(Exception):
    pass

class DatoInvalidoError(Exception):    
    pass

class TelefonoInvalidoError(Exception):
    pass

class DireccionInvalidaError(Exception):
    pass