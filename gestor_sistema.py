
"""
Modulo: gestor_sistema.py

Administra de manera centralizada los clientes,
servicios y reservas de Software FJ.

Utiliza listas internas, validaciones y excepciones
personalizadas. No utiliza bases de datos.
"""

from datetime import timedelta

from clientes import Cliente
from servicios import Servicio
from reservas import Reserva

from excepciones import (
    DatosInvalidosError,
    ClienteDuplicadoError,
    ReservaInvalidaError,
    ServicioNoDisponibleError,
    OperacionNoPermitidaError,
    registrar_evento,
    registrar_error
)


# ==================================================
# 1. CLASE GESTOR DEL SISTEMA
# ==================================================

class GestorSistema:
    """
    Clase principal encargada de administrar
    clientes, servicios y reservas.
    """

    def __init__(self):

        # Listas internas del sistema.
        self._clientes = []
        self._servicios = []
        self._reservas = []

        registrar_evento(
            "Gestor central de Software FJ inicializado."
        )

    # ==================================================
    # 2. REGISTRAR CLIENTE
    # ==================================================

    def registrar_cliente(self, cliente):

        if not isinstance(cliente, Cliente):
            error = DatosInvalidosError(
                "El objeto recibido no es un cliente valido."
            )
            registrar_error("Intento de registrar cliente invalido", error)
            raise error

        # Comprobar si el documento ya existe.
        for cliente_existente in self._clientes:

            if cliente_existente.documento == cliente.documento:

                error = ClienteDuplicadoError(
                    "Ya existe un cliente registrado con ese documento."
                )

                registrar_error("Cliente duplicado", error)
                raise error

        # Incorporar el cliente a la lista.
        self._clientes.append(cliente)

        registrar_evento(
            f"Cliente incorporado al gestor: {cliente.nombre}."
        )

        return cliente

    # ==================================================
    # 3. REGISTRAR SERVICIO
    # ==================================================

    def registrar_servicio(self, servicio):

        if not isinstance(servicio, Servicio):
            error = DatosInvalidosError(
                "El objeto recibido no es un servicio valido."
            )
            registrar_error("Intento de registrar servicio invalido", error)
            raise error

        for servicio_existente in self._servicios:

            if servicio_existente.identificador == servicio.identificador:

                error = DatosInvalidosError(
                    "Ya existe un servicio con ese identificador."
                )

                registrar_error("Servicio duplicado", error)
                raise error

        self._servicios.append(servicio)

        registrar_evento(
            f"Servicio incorporado al gestor: {servicio.nombre}."
        )

        return servicio

    # ==================================================
    # 4. BUSCAR CLIENTE
    # ==================================================

    def buscar_cliente(self, documento):

        if not isinstance(documento, str) or not documento.strip():
            raise DatosInvalidosError(
                "Debe proporcionar un documento valido."
            )

        for cliente in self._clientes:

            if cliente.documento == documento.strip():
                return cliente

        raise DatosInvalidosError(
            "No se encontro un cliente con ese documento."
        )

    # ==================================================
    # 5. BUSCAR SERVICIO
    # ==================================================

    def buscar_servicio(self, identificador):

        if not isinstance(identificador, str) or not identificador.strip():
            raise DatosInvalidosError(
                "Debe proporcionar un identificador de servicio."
            )

        for servicio in self._servicios:

            if servicio.identificador == identificador.strip():
                return servicio

        raise DatosInvalidosError(
            "No se encontro el servicio solicitado."
        )

    # ==================================================
    # 6. BUSCAR RESERVA
    # ==================================================

    def buscar_reserva(self, identificador):

        if not isinstance(identificador, str) or not identificador.strip():
            raise DatosInvalidosError(
                "Debe proporcionar un identificador de reserva."
            )

        for reserva in self._reservas:

            if reserva.identificador == identificador.strip():
                return reserva

        raise ReservaInvalidaError(
            "No se encontro la reserva solicitada."
        )

    # ==================================================
    # 7. VALIDAR CONFLICTOS DE HORARIOS
    # ==================================================

    def _validar_conflicto_horario(
        self,
        servicio,
        fecha,
        duracion
    ):
        """
        Impide que dos reservas activas del mismo
        servicio ocupen horarios coincidentes.
        """

        nueva_fecha_fin = fecha + timedelta(hours=duracion)

        for reserva in self._reservas:

            # Ignorar reservas canceladas.
            if reserva.estado == Reserva.CANCELADA:
                continue

            # Comparar solamente reservas del mismo servicio.
            if (
                reserva.servicio.identificador
                != servicio.identificador
            ):
                continue

            fecha_existente_inicio = reserva.fecha

            fecha_existente_fin = (
                reserva.fecha
                + timedelta(hours=reserva.duracion)
            )

            # Comprobar superposicion de horarios.
            if (
                fecha < fecha_existente_fin
                and nueva_fecha_fin > fecha_existente_inicio
            ):

                raise ReservaInvalidaError(
                    "El servicio ya tiene una reserva "
                    "en ese horario."
                )

    # ==================================================
    # 8. CREAR RESERVA
    # ==================================================

    def crear_reserva(
        self,
        identificador,
        documento_cliente,
        identificador_servicio,
        fecha,
        duracion,
        parametros_servicio=None,
        descuento=0,
        impuesto=0
    ):
        """
        Busca el cliente y el servicio, comprueba
        disponibilidad y crea una reserva.
        """

        try:

            # Comprobar identificador repetido.
            for reserva_existente in self._reservas:

                if reserva_existente.identificador == identificador:

                    raise ReservaInvalidaError(
                        "El identificador de reserva ya existe."
                    )

            # Buscar cliente.
            try:
                cliente = self.buscar_cliente(documento_cliente)

            except DatosInvalidosError as error:
                raise ReservaInvalidaError(
                    "No se puede crear la reserva porque "
                    "el cliente no esta registrado."
                ) from error

            # Buscar servicio.
            try:
                servicio = self.buscar_servicio(
                    identificador_servicio
                )

            except DatosInvalidosError as error:
                raise ReservaInvalidaError(
                    "No se puede crear la reserva porque "
                    "el servicio no esta registrado."
                ) from error

            # Validar disponibilidad del servicio.
            servicio.verificar_disponibilidad()

            # Comprobar conflicto de horarios.
            self._validar_conflicto_horario(
                servicio,
                fecha,
                duracion
            )

            # Crear el objeto reserva.
            reserva = Reserva(
                identificador,
                cliente,
                servicio,
                fecha,
                duracion,
                parametros_servicio,
                descuento,
                impuesto
            )

        except (
            DatosInvalidosError,
            ReservaInvalidaError,
            ServicioNoDisponibleError
        ) as error:

            registrar_error(
                "No fue posible crear la reserva",
                error
            )

            raise

        else:

            # Guardar la reserva en la lista.
            self._reservas.append(reserva)

            registrar_evento(
                f"Reserva {identificador} incorporada "
                "al gestor central."
            )

            return reserva

        finally:

            registrar_evento(
                f"Finalizo el intento de creacion "
                f"de la reserva {identificador}."
            )

    # ==================================================
    # 9. CONFIRMAR RESERVA
    # ==================================================

    def confirmar_reserva(self, identificador):

        reserva = self.buscar_reserva(identificador)

        resultado = reserva.confirmar()

        registrar_evento(
            f"Gestor: reserva {identificador} confirmada."
        )

        return resultado

    # ==================================================
    # 10. CANCELAR RESERVA
    # ==================================================

    def cancelar_reserva(self, identificador):

        reserva = self.buscar_reserva(identificador)

        resultado = reserva.cancelar()

        registrar_evento(
            f"Gestor: reserva {identificador} cancelada."
        )

        return resultado

    # ==================================================
    # 11. LISTAR CLIENTES
    # ==================================================

    def listar_clientes(self):

        return self._clientes.copy()

    # ==================================================
    # 12. LISTAR SERVICIOS
    # ==================================================

    def listar_servicios(self):

        return self._servicios.copy()

    # ==================================================
    # 13. LISTAR RESERVAS
    # ==================================================

    def listar_reservas(self):

        return self._reservas.copy()

    # ==================================================
    # 14. RESUMEN GENERAL DEL SISTEMA
    # ==================================================

    def obtener_resumen_general(self):

        pendientes = sum(
            1 for reserva in self._reservas
            if reserva.estado == Reserva.PENDIENTE
        )

        confirmadas = sum(
            1 for reserva in self._reservas
            if reserva.estado == Reserva.CONFIRMADA
        )

        canceladas = sum(
            1 for reserva in self._reservas
            if reserva.estado == Reserva.CANCELADA
        )

        return (
            "\n========== SOFTWARE FJ ==========\n"
            f"Clientes registrados: {len(self._clientes)}\n"
            f"Servicios registrados: {len(self._servicios)}\n"
            f"Total de reservas: {len(self._reservas)}\n"
            f"Reservas pendientes: {pendientes}\n"
            f"Reservas confirmadas: {confirmadas}\n"
            f"Reservas canceladas: {canceladas}\n"
            "================================"
        )
