
"""
Modulo: servicios.py

Define la clase abstracta Servicio y sus tres
especializaciones para el sistema Software FJ.
"""

from abc import abstractmethod

from entidades import Entidad

from excepciones import (
    DatosInvalidosError,
    ServicioNoDisponibleError,
    registrar_evento,
    registrar_error
)


# ==================================================
# 1. CLASE ABSTRACTA SERVICIO
# ==================================================

class Servicio(Entidad):
    """
    Clase abstracta que representa un servicio general.

    Los servicios especializados deben implementar
    el calculo de costos y la validacion de parametros.
    """

    def __init__(
        self,
        identificador,
        nombre,
        tarifa_base,
        disponible=True
    ):

        # Validar la tarifa.
        if (
            not isinstance(tarifa_base, (int, float))
            or isinstance(tarifa_base, bool)
            or tarifa_base <= 0
        ):
            error = DatosInvalidosError(
                "La tarifa base debe ser un numero positivo."
            )
            registrar_error("Tarifa de servicio invalida", error)
            raise error

        # Validar disponibilidad.
        if not isinstance(disponible, bool):
            error = DatosInvalidosError(
                "La disponibilidad debe ser verdadera o falsa."
            )
            registrar_error("Disponibilidad invalida", error)
            raise error

        # Inicializar los atributos heredados.
        super().__init__(identificador, nombre)

        self._tarifa_base = float(tarifa_base)
        self._disponible = disponible

        registrar_evento(
            f"Servicio creado: {self._nombre} "
            f"| Tarifa: {self._tarifa_base}"
        )

    # ==================================================
    # 2. PROPIEDAD DE TARIFA
    # ==================================================

    @property
    def tarifa_base(self):
        return self._tarifa_base

    # ==================================================
    # 3. PROPIEDAD DE DISPONIBILIDAD
    # ==================================================

    @property
    def disponible(self):
        return self._disponible

    # ==================================================
    # 4. VALIDAR DISPONIBILIDAD
    # ==================================================

    def verificar_disponibilidad(self):

        if not self._disponible:
            error = ServicioNoDisponibleError(
                f"El servicio {self.nombre} no esta disponible."
            )

            registrar_error("Servicio no disponible", error)
            raise error

        return True

    # ==================================================
    # 5. VALIDAR LOS DATOS DEL CALCULO
    # ==================================================

    def _validar_calculo(self, duracion, descuento, impuesto):

        if (
            not isinstance(duracion, (int, float))
            or isinstance(duracion, bool)
            or duracion <= 0
        ):
            error = DatosInvalidosError(
                "La duracion debe ser un numero positivo."
            )
            registrar_error("Duracion invalida", error)
            raise error

        if (
            not isinstance(descuento, (int, float))
            or isinstance(descuento, bool)
            or not 0 <= descuento <= 100
        ):
            error = DatosInvalidosError(
                "El descuento debe estar entre 0 y 100."
            )
            registrar_error("Descuento invalido", error)
            raise error

        if (
            not isinstance(impuesto, (int, float))
            or isinstance(impuesto, bool)
            or not 0 <= impuesto <= 100
        ):
            error = DatosInvalidosError(
                "El impuesto debe estar entre 0 y 100."
            )
            registrar_error("Impuesto invalido", error)
            raise error

    # ==================================================
    # 6. METODOS ABSTRACTOS
    # ==================================================

    @abstractmethod
    def calcular_costo(self, duracion, descuento=0, impuesto=0):
        pass

    @abstractmethod
    def validar_parametros(self, **kwargs):
        pass


# ==================================================
# 7. SERVICIO DE RESERVA DE SALAS
# ==================================================

class ReservaSala(Servicio):
    """
    Servicio especializado para reservar salas.
    """

    def __init__(
        self,
        identificador,
        nombre,
        tarifa_base,
        capacidad,
        disponible=True
    ):

        if (
            not isinstance(capacidad, int)
            or isinstance(capacidad, bool)
            or capacidad <= 0
        ):
            error = DatosInvalidosError(
                "La capacidad debe ser un entero positivo."
            )
            registrar_error("Capacidad de sala invalida", error)
            raise error

        super().__init__(
            identificador,
            nombre,
            tarifa_base,
            disponible
        )

        self._capacidad = capacidad

    @property
    def capacidad(self):
        return self._capacidad

    def validar_parametros(self, **kwargs):

        personas = kwargs.get("personas")

        if (
            not isinstance(personas, int)
            or isinstance(personas, bool)
            or personas <= 0
        ):
            raise DatosInvalidosError(
                "La cantidad de personas debe ser positiva."
            )

        if personas > self._capacidad:
            raise DatosInvalidosError(
                "La cantidad de personas supera la capacidad de la sala."
            )

        self.verificar_disponibilidad()
        return True

    def calcular_costo(self, duracion, descuento=0, impuesto=0):

        self._validar_calculo(duracion, descuento, impuesto)

        costo = self._tarifa_base * duracion
        costo -= costo * (descuento / 100)
        costo += costo * (impuesto / 100)

        return round(costo, 2)

    def obtener_descripcion(self):

        return (
            f"Reserva de sala: {self.nombre} | "
            f"Capacidad: {self.capacidad} personas | "
            f"Tarifa: ${self.tarifa_base:.2f}"
        )


# ==================================================
# 8. SERVICIO DE ALQUILER DE EQUIPOS
# ==================================================

class AlquilerEquipo(Servicio):
    """
    Servicio especializado en alquiler de equipos.
    """

    def __init__(
        self,
        identificador,
        nombre,
        tarifa_base,
        unidades_disponibles,
        disponible=True
    ):

        if (
            not isinstance(unidades_disponibles, int)
            or isinstance(unidades_disponibles, bool)
            or unidades_disponibles < 0
        ):
            error = DatosInvalidosError(
                "Las unidades deben ser un entero no negativo."
            )
            registrar_error("Cantidad de equipos invalida", error)
            raise error

        super().__init__(
            identificador,
            nombre,
            tarifa_base,
            disponible
        )

        self._unidades_disponibles = unidades_disponibles

    @property
    def unidades_disponibles(self):
        return self._unidades_disponibles

    def validar_parametros(self, **kwargs):

        cantidad = kwargs.get("cantidad")

        if (
            not isinstance(cantidad, int)
            or isinstance(cantidad, bool)
            or cantidad <= 0
        ):
            raise DatosInvalidosError(
                "La cantidad de equipos debe ser positiva."
            )

        if cantidad > self._unidades_disponibles:
            raise ServicioNoDisponibleError(
                "No hay suficientes equipos disponibles."
            )

        self.verificar_disponibilidad()
        return True

    def calcular_costo(self, duracion, descuento=0, impuesto=0):

        self._validar_calculo(duracion, descuento, impuesto)

        costo = self._tarifa_base * duracion
        costo -= costo * (descuento / 100)
        costo += costo * (impuesto / 100)

        return round(costo, 2)

    def obtener_descripcion(self):

        return (
            f"Alquiler de equipos: {self.nombre} | "
            f"Unidades disponibles: {self.unidades_disponibles} | "
            f"Tarifa: ${self.tarifa_base:.2f}"
        )


# ==================================================
# 9. SERVICIO DE ASESORIAS ESPECIALIZADAS
# ==================================================

class AsesoriaEspecializada(Servicio):
    """
    Servicio de asesoria y consultoria especializada.
    """

    def __init__(
        self,
        identificador,
        nombre,
        tarifa_base,
        especialidad,
        disponible=True
    ):

        if (
            not isinstance(especialidad, str)
            or not especialidad.strip()
        ):
            error = DatosInvalidosError(
                "La especialidad es obligatoria."
            )
            registrar_error("Especialidad invalida", error)
            raise error

        super().__init__(
            identificador,
            nombre,
            tarifa_base,
            disponible
        )

        self._especialidad = especialidad.strip()

    @property
    def especialidad(self):
        return self._especialidad

    def validar_parametros(self, **kwargs):

        tema = kwargs.get("tema")

        if not isinstance(tema, str) or not tema.strip():
            raise DatosInvalidosError(
                "El tema de la asesoria es obligatorio."
            )

        self.verificar_disponibilidad()
        return True

    def calcular_costo(self, duracion, descuento=0, impuesto=0):

        self._validar_calculo(duracion, descuento, impuesto)

        costo = self._tarifa_base * duracion
        costo -= costo * (descuento / 100)
        costo += costo * (impuesto / 100)

        return round(costo, 2)

    def obtener_descripcion(self):

        return (
            f"Asesoria: {self.nombre} | "
            f"Especialidad: {self.especialidad} | "
            f"Tarifa: ${self.tarifa_base:.2f}"
        )
