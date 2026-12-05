
"""
Modulo de excepciones y registro de eventos
del sistema Software FJ.

Este modulo centraliza el manejo de errores y permite
guardar los eventos importantes en un archivo de logs.
"""

import logging
from pathlib import Path


# ==================================================
# 1. CONFIGURACION DEL ARCHIVO DE LOGS
# ==================================================

# Obtener la ubicacion de la carpeta del proyecto.
RUTA_PROYECTO = Path(__file__).resolve().parent

# Crear la carpeta logs si todavia no existe.
RUTA_LOGS = RUTA_PROYECTO / "logs"
RUTA_LOGS.mkdir(parents=True, exist_ok=True)

# Definir la ubicacion del archivo de registro.
ARCHIVO_LOG = RUTA_LOGS / "sistema.log"


# ==================================================
# 2. CONFIGURACION DEL LOGGER
# ==================================================

# Crear el registro central del sistema.
logger = logging.getLogger("SoftwareFJ")

# Definir el nivel minimo de registro.
logger.setLevel(logging.INFO)

# Evitar que los mensajes se dupliquen.
logger.propagate = False

# Configurar el archivo de registro una sola vez.
if not logger.handlers:

    # Definir el formato de los mensajes.
    formato = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Crear el manejador del archivo.
    manejador_archivo = logging.FileHandler(
        ARCHIVO_LOG,
        encoding="utf-8"
    )

    # Aplicar el formato.
    manejador_archivo.setFormatter(formato)

    # Agregar el manejador al logger.
    logger.addHandler(manejador_archivo)


# ==================================================
# 3. FUNCIONES PARA REGISTRAR EVENTOS Y ERRORES
# ==================================================

def registrar_evento(mensaje):
    """
    Registra una operacion importante del sistema.
    """

    logger.info(mensaje)


def registrar_error(mensaje, error=None):
    """
    Registra un error en el archivo de logs.

    Si recibe una excepcion, tambien guarda su
    informacion y el seguimiento del error.
    """

    if error is not None:

        logger.error(
            "%s: %s",
            mensaje,
            error,
            exc_info=(
                type(error),
                error,
                error.__traceback__
            )
        )

    else:
        logger.error(mensaje)


# ==================================================
# 4. EXCEPCIONES PERSONALIZADAS
# ==================================================

class ErrorSistema(Exception):
    """
    Excepcion general del sistema Software FJ.
    """
    pass


class DatosInvalidosError(ErrorSistema):
    """
    Se genera cuando los datos ingresados son invalidos.
    """
    pass


class ClienteDuplicadoError(ErrorSistema):
    """
    Se genera cuando se intenta registrar un cliente
    que ya existe.
    """
    pass


class ServicioNoDisponibleError(ErrorSistema):
    """
    Se genera cuando un servicio no esta disponible.
    """
    pass


class ReservaInvalidaError(ErrorSistema):
    """
    Se genera cuando una reserva presenta problemas.
    """
    pass


class OperacionNoPermitidaError(ErrorSistema):
    """
    Se genera cuando se intenta realizar una operacion
    que no esta permitida.
    """
    pass


# ==================================================
# 5. MENSAJE DE INICIO DEL MODULO
# ==================================================

registrar_evento("Modulo de excepciones de Software FJ inicializado.")
