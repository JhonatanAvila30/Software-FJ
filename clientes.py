
"""
Modulo: clientes.py

Contiene la clase Cliente para gestionar los datos
personales y las validaciones de los clientes de
Software FJ.
"""

import re

from entidades import Entidad

from excepciones import (
    DatosInvalidosError,
    registrar_evento,
    registrar_error
)


# ==================================================
# 1. CLASE CLIENTE
# ==================================================

class Cliente(Entidad):
    """
    Representa un cliente de Software FJ.

    Hereda de Entidad e implementa validaciones
    para proteger los datos personales.
    """

    def __init__(
        self,
        identificador,
        nombre,
        documento,
        correo,
        telefono
    ):

        # Validar todos los datos antes de crear el objeto.
        self._validar_nombre(nombre)
        self._validar_documento(documento)
        self._validar_correo(correo)
        self._validar_telefono(telefono)

        # Inicializar los atributos heredados.
        super().__init__(identificador, nombre)

        # Encapsular los datos personales.
        self._documento = documento.strip()
        self._correo = correo.strip().lower()
        self._telefono = telefono.strip()

        # Registrar el cliente creado.
        registrar_evento(
            f"Cliente registrado: {self._nombre} "
            f"| Documento: {self._documento}"
        )

    # ==================================================
    # 2. VALIDACION DEL NOMBRE
    # ==================================================

    @staticmethod
    def _validar_nombre(nombre):

        if not isinstance(nombre, str):
            error = DatosInvalidosError(
                "El nombre debe ser un texto."
            )
            registrar_error("Nombre de cliente invalido", error)
            raise error

        if not nombre.strip():
            error = DatosInvalidosError(
                "El nombre del cliente es obligatorio."
            )
            registrar_error("Nombre de cliente vacio", error)
            raise error

        if len(nombre.strip()) < 3:
            error = DatosInvalidosError(
                "El nombre debe tener al menos 3 caracteres."
            )
            registrar_error("Nombre demasiado corto", error)
            raise error

        if not re.fullmatch(
            r"[A-Za-zÁÉÍÓÚáéíóúÑñÜü\s'-]+",
            nombre.strip()
        ):
            error = DatosInvalidosError(
                "El nombre contiene caracteres no permitidos."
            )
            registrar_error("Nombre con caracteres invalidos", error)
            raise error

    # ==================================================
    # 3. VALIDACION DEL DOCUMENTO
    # ==================================================

    @staticmethod
    def _validar_documento(documento):

        if not isinstance(documento, str):
            error = DatosInvalidosError(
                "El documento debe ingresarse como texto."
            )
            registrar_error("Documento invalido", error)
            raise error

        if not re.fullmatch(r"\d{5,15}", documento.strip()):
            error = DatosInvalidosError(
                "El documento debe contener entre 5 y 15 digitos."
            )
            registrar_error("Documento con formato incorrecto", error)
            raise error

    # ==================================================
    # 4. VALIDACION DEL CORREO
    # ==================================================

    @staticmethod
    def _validar_correo(correo):

        if not isinstance(correo, str):
            error = DatosInvalidosError(
                "El correo debe ser un texto."
            )
            registrar_error("Correo invalido", error)
            raise error

        patron = r"^[\w.+-]+@[\w-]+(?:\.[\w-]+)+$"

        if not re.fullmatch(patron, correo.strip()):
            error = DatosInvalidosError(
                "El correo electronico no tiene un formato valido."
            )
            registrar_error("Correo con formato incorrecto", error)
            raise error

    # ==================================================
    # 5. VALIDACION DEL TELEFONO
    # ==================================================

    @staticmethod
    def _validar_telefono(telefono):

        if not isinstance(telefono, str):
            error = DatosInvalidosError(
                "El telefono debe ingresarse como texto."
            )
            registrar_error("Telefono invalido", error)
            raise error

        if not re.fullmatch(r"\d{7,15}", telefono.strip()):
            error = DatosInvalidosError(
                "El telefono debe contener entre 7 y 15 digitos."
            )
            registrar_error("Telefono con formato incorrecto", error)
            raise error

    # ==================================================
    # 6. PROPIEDAD DEL DOCUMENTO
    # ==================================================

    @property
    def documento(self):
        return self._documento

    # ==================================================
    # 7. PROPIEDAD DEL CORREO
    # ==================================================

    @property
    def correo(self):
        return self._correo

    # ==================================================
    # 8. PROPIEDAD DEL TELEFONO
    # ==================================================

    @property
    def telefono(self):
        return self._telefono

    # ==================================================
    # 9. IMPLEMENTACION DEL METODO ABSTRACTO
    # ==================================================

    def obtener_descripcion(self):
        """
        Devuelve la descripcion general del cliente.
        """

        return (
            f"Cliente: {self.nombre} | "
            f"Identificador: {self.identificador} | "
            f"Documento: {self.documento} | "
            f"Correo: {self.correo} | "
            f"Telefono: {self.telefono}"
        )
