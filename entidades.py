
"""
Modulo: entidades.py

Define la clase abstracta Entidad, que sirve como
estructura general para los elementos principales
del sistema Software FJ.
"""

# Importar herramientas para crear clases abstractas.
from abc import ABC, abstractmethod

# Importar excepciones y registro de eventos.
from excepciones import (
    DatosInvalidosError,
    registrar_evento,
    registrar_error
)


# ==================================================
# 1. CLASE ABSTRACTA ENTIDAD
# ==================================================

class Entidad(ABC):
    """
    Clase abstracta que representa una entidad general
    dentro del sistema Software FJ.

    Las clases que hereden de Entidad deberan implementar
    el metodo obtener_descripcion().
    """

    def __init__(self, identificador, nombre):

        # Validar que el identificador no este vacio.
        if not isinstance(identificador, str) or not identificador.strip():
            error = DatosInvalidosError(
                "El identificador de la entidad es obligatorio."
            )
            registrar_error("Error al crear una entidad", error)
            raise error

        # Validar que el nombre sea correcto.
        if not isinstance(nombre, str) or not nombre.strip():
            error = DatosInvalidosError(
                "El nombre de la entidad es obligatorio."
            )
            registrar_error("Error al crear una entidad", error)
            raise error

        # Encapsular los atributos.
        self._identificador = identificador.strip()
        self._nombre = nombre.strip()

        # Registrar la creacion de la entidad.
        registrar_evento(
            f"Entidad creada: {self._nombre} "
            f"con identificador {self._identificador}."
        )

    # ==================================================
    # 2. PROPIEDAD DEL IDENTIFICADOR
    # ==================================================

    @property
    def identificador(self):
        """
        Permite consultar el identificador.
        """
        return self._identificador

    # ==================================================
    # 3. PROPIEDAD DEL NOMBRE
    # ==================================================

    @property
    def nombre(self):
        """
        Permite consultar el nombre.
        """
        return self._nombre

    # ==================================================
    # 4. METODO ABSTRACTO
    # ==================================================

    @abstractmethod
    def obtener_descripcion(self):
        """
        Metodo abstracto que deben implementar
        obligatoriamente las clases derivadas.
        """
        pass
