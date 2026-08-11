class ErrorValidacion(Exception):
    """Clase base para errores de validación de clientes."""
    pass

class EmailInvalidoError(ErrorValidacion):
    """Se lanza cuando el formato del email es incorrecto."""
    pass

class TelefonoInvalidoError(ErrorValidacion):
    """Se lanza cuando el teléfono no cumple con los requisitos."""
    pass

class DireccionInvalidaError(ErrorValidacion):
    """Se lanza cuando la dirección está vacía o es muy corta."""
    pass

class RutInvalidoError(ErrorValidacion):
    """Se lanza cuando el RUT no cumple el formato o el dígito verificador no coincide."""
    pass

class ClienteDuplicadoError(ErrorValidacion):
    """Se lanza al intentar crear un cliente con un identificador que ya existe en el sistema."""
    pass