class ClienteInvalidoError(Exception):
    """Excepción lanzada cuando los datos del cliente no son válidos."""
    pass

class ServicioNoDisponibleError(Exception):
    """Excepción lanzada cuando el servicio solicitado no está disponible."""
    pass

class ReservaInvalidaError(Exception):
    """Excepción lanzada cuando la reserva no se puede realizar."""
    pass

class DuracionInvalidaError(Exception):
    """Excepción lanzada cuando la duración de la reserva es incorrecta."""
    pass
