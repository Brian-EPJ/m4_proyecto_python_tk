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