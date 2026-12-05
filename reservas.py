
"""
Modulo: reservas.py

Gestiona las reservas de clientes y servicios
del sistema Software FJ.
"""

from datetime import datetime

from clientes import Cliente
from servicios import Servicio

from excepciones import (
    DatosInvalidosError,
    ReservaInvalidaError,
    OperacionNoPermitidaError,
    registrar_evento,
    registrar_error
)


# ==================================================
# 1. CLASE RESERVA
# ==================================================

class Reserva:
    """
    Representa una reserva realizada por un cliente
    para utilizar uno de los servicios de Software FJ.
    """

    # Estados permitidos para las reservas.
    PENDIENTE = "Pendiente"
    CONFIRMADA = "Confirmada"
    CANCELADA = "Cancelada"

    def __init__(
        self,
        identificador,
        cliente,
        servicio,
        fecha,
        duracion,
        parametros_servicio=None,
        descuento=0,
        impuesto=0
    ):

        # ------------------------------------------
        # Validar identificador
        # ------------------------------------------

        if not isinstance(identificador, str) or not identificador.strip():
            error = ReservaInvalidaError(
                "El identificador de la reserva es obligatorio."
            )
            registrar_error("Identificador de reserva invalido", error)
            raise error

        # ------------------------------------------
        # Validar cliente
        # ------------------------------------------

        if not isinstance(cliente, Cliente):
            error = ReservaInvalidaError(
                "La reserva debe estar asociada a un cliente valido."
            )
            registrar_error("Cliente invalido en reserva", error)
            raise error

        # ------------------------------------------
        # Validar servicio
        # ------------------------------------------

        if not isinstance(servicio, Servicio):
            error = ReservaInvalidaError(
                "La reserva debe estar asociada a un servicio valido."
            )
            registrar_error("Servicio invalido en reserva", error)
            raise error

        # ------------------------------------------
        # Validar fecha
        # ------------------------------------------

        if not isinstance(fecha, datetime):
            error = DatosInvalidosError(
                "La fecha debe ser un objeto datetime."
            )
            registrar_error("Fecha de reserva invalida", error)
            raise error

        # ------------------------------------------
        # Validar duracion
        # ------------------------------------------

        if (
            not isinstance(duracion, (int, float))
            or isinstance(duracion, bool)
            or duracion <= 0
        ):
            error = DatosInvalidosError(
                "La duracion debe ser un numero positivo."
            )
            registrar_error("Duracion de reserva invalida", error)
            raise error

        # ------------------------------------------
        # Validar parametros del servicio
        # ------------------------------------------

        if parametros_servicio is None:
            parametros_servicio = {}

        if not isinstance(parametros_servicio, dict):
            error = DatosInvalidosError(
                "Los parametros del servicio deben ser un diccionario."
            )
            registrar_error("Parametros de servicio invalidos", error)
            raise error

        # ------------------------------------------
        # Validar descuento e impuesto
        # ------------------------------------------

        servicio._validar_calculo(
            duracion,
            descuento,
            impuesto
        )

        # Verificar que el servicio pueda utilizarse.
        servicio.verificar_disponibilidad()

        # Validar los requisitos especificos del servicio.
        servicio.validar_parametros(**parametros_servicio)

        # ------------------------------------------
        # Calcular costo
        # ------------------------------------------

        costo = servicio.calcular_costo(
            duracion,
            descuento,
            impuesto
        )

        # ------------------------------------------
        # Guardar atributos de la reserva
        # ------------------------------------------

        self._identificador = identificador.strip()
        self._cliente = cliente
        self._servicio = servicio
        self._fecha = fecha
        self._duracion = duracion
        self._costo = costo
        self._estado = self.PENDIENTE

        # Registrar creacion.
        registrar_evento(
            f"Reserva creada: {self._identificador} "
            f"| Cliente: {cliente.nombre} "
            f"| Servicio: {servicio.nombre} "
            f"| Estado: {self._estado}"
        )

    # ==================================================
    # 2. PROPIEDADES DE LA RESERVA
    # ==================================================

    @property
    def identificador(self):
        return self._identificador

    @property
    def cliente(self):
        return self._cliente

    @property
    def servicio(self):
        return self._servicio

    @property
    def fecha(self):
        return self._fecha

    @property
    def duracion(self):
        return self._duracion

    @property
    def costo(self):
        return self._costo

    @property
    def estado(self):
        return self._estado

    # ==================================================
    # 3. CONFIRMAR RESERVA
    # ==================================================

    def confirmar(self):
        """
        Cambia el estado de pendiente a confirmada.
        """

        if self._estado == self.CANCELADA:
            error = OperacionNoPermitidaError(
                "No se puede confirmar una reserva cancelada."
            )
            registrar_error("Intento de confirmar reserva cancelada", error)
            raise error

        if self._estado == self.CONFIRMADA:
            error = OperacionNoPermitidaError(
                "La reserva ya se encuentra confirmada."
            )
            registrar_error("Reserva confirmada anteriormente", error)
            raise error

        self._estado = self.CONFIRMADA

        registrar_evento(
            f"Reserva {self._identificador} confirmada correctamente."
        )

        return True

    # ==================================================
    # 4. CANCELAR RESERVA
    # ==================================================

    def cancelar(self):
        """
        Cambia el estado de pendiente o confirmada
        a cancelada.
        """

        if self._estado == self.CANCELADA:
            error = OperacionNoPermitidaError(
                "La reserva ya se encuentra cancelada."
            )
            registrar_error("Intento de cancelar reserva cancelada", error)
            raise error

        self._estado = self.CANCELADA

        registrar_evento(
            f"Reserva {self._identificador} cancelada correctamente."
        )

        return True

    # ==================================================
    # 5. OBTENER RESUMEN
    # ==================================================

    def obtener_resumen(self):
        """
        Devuelve la informacion completa de la reserva.
        """

        return (
            "\n========== RESUMEN DE RESERVA ==========\n"
            f"Identificador: {self.identificador}\n"
            f"Cliente: {self.cliente.nombre}\n"
            f"Documento: {self.cliente.documento}\n"
            f"Servicio: {self.servicio.nombre}\n"
            f"Fecha: {self.fecha.strftime('%d/%m/%Y %H:%M')}\n"
            f"Duracion: {self.duracion} horas\n"
            f"Costo: ${self.costo:,.2f}\n"
            f"Estado: {self.estado}\n"
            "========================================"
        )
