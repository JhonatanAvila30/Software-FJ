
"""
====================================================
SOFTWARE FJ
Sistema de gestion de clientes, servicios y reservas
====================================================

Archivo principal del proyecto.
Integra todos los modulos del sistema.
"""

from datetime import datetime
from excepciones import registrar_error

from gestor_sistema import GestorSistema
from clientes import Cliente

from servicios import (
    ReservaSala,
    AlquilerEquipo,
    AsesoriaEspecializada
)


# ==================================================
# 1. INICIALIZAR EL SISTEMA
# ==================================================

gestor = GestorSistema()


# ==================================================
# 2. FUNCIONES GENERALES
# ==================================================

def mostrar_encabezado():

    print("\n")
    print("=" * 55)
    print("                    SOFTWARE FJ")
    print("          SISTEMA DE GESTION DE SERVICIOS")
    print("=" * 55)


def mostrar_menu():

    print("\n")
    print("============== MENU PRINCIPAL ==============")
    print("1. Registrar cliente")
    print("2. Registrar servicio")
    print("3. Consultar clientes")
    print("4. Consultar servicios")
    print("5. Crear reserva")
    print("6. Consultar reservas")
    print("7. Confirmar reserva")
    print("8. Cancelar reserva")
    print("9. Consultar resumen general")
    print("10. Salir")
    print("=" * 45)


def pausar():

    input("\nPresione ENTER para regresar al menu...")


def leer_entero(mensaje):

    while True:

        try:
            return int(input(mensaje))

        except ValueError:
            print("Error: debe ingresar un numero entero.")


def leer_decimal(mensaje):

    while True:

        try:

            valor = float(input(mensaje))

            return valor

        except ValueError:
            print("Error: debe ingresar un valor numerico.")


# ==================================================
# 3. REGISTRAR CLIENTE
# ==================================================

def registrar_cliente():

    print("\n========== REGISTRO DE CLIENTE ==========")

    identificador = input("Identificador: ").strip()

    nombre = input("Nombre completo: ").strip()

    documento = input("Documento: ").strip()

    correo = input("Correo electronico: ").strip()

    telefono = input("Telefono: ").strip()

    cliente = Cliente(
        identificador,
        nombre,
        documento,
        correo,
        telefono
    )

    gestor.registrar_cliente(cliente)

    print("\nCliente registrado correctamente.")

    print("Nombre:", cliente.nombre)
    print("Documento:", cliente.documento)


# ==================================================
# 4. REGISTRAR SERVICIO
# ==================================================

def registrar_servicio():

    print("\n========== REGISTRO DE SERVICIO ==========")

    print("1. Reserva de sala")
    print("2. Alquiler de equipos")
    print("3. Asesoria especializada")

    opcion = input("\nSeleccione el tipo de servicio: ").strip()

    if opcion not in ("1", "2", "3"):

        print("Tipo de servicio incorrecto.")
        return

    identificador = input("Identificador: ").strip()

    nombre = input("Nombre del servicio: ").strip()

    tarifa = leer_decimal("Tarifa por hora: ")

    if opcion == "1":

        capacidad = leer_entero("Capacidad de personas: ")

        servicio = ReservaSala(
            identificador,
            nombre,
            tarifa,
            capacidad
        )

    elif opcion == "2":

        unidades = leer_entero("Unidades disponibles: ")

        servicio = AlquilerEquipo(
            identificador,
            nombre,
            tarifa,
            unidades
        )

    else:

        especialidad = input("Especialidad: ").strip()

        servicio = AsesoriaEspecializada(
            identificador,
            nombre,
            tarifa,
            especialidad
        )

    gestor.registrar_servicio(servicio)

    print("\nServicio registrado correctamente.")

    print("Identificador:", servicio.identificador)
    print("Nombre:", servicio.nombre)


# ==================================================
# 5. CONSULTAR CLIENTES
# ==================================================

def consultar_clientes():

    print("\n========== CLIENTES REGISTRADOS ==========")

    clientes = gestor.listar_clientes()

    if len(clientes) == 0:

        print("No hay clientes registrados.")
        return

    print("Total de clientes:", len(clientes))

    for cliente in clientes:

        print("\n------------------------------------------")

        print("Identificador:", cliente.identificador)

        print("Nombre:", cliente.nombre)

        print("Documento:", cliente.documento)

        print("Correo:", cliente.correo)

        print("Telefono:", cliente.telefono)

    print("\n------------------------------------------")


# ==================================================
# 6. CONSULTAR SERVICIOS
# ==================================================


def consultar_servicios():

    print("\n========== SERVICIOS REGISTRADOS ==========")

    servicios = gestor.listar_servicios()

    if len(servicios) == 0:

        print("No hay servicios registrados.")
        return

    print("Total de servicios:", len(servicios))

    for servicio in servicios:

        print("\n------------------------------------------")

        # Mostrar identificador
        print("Identificador:", servicio.identificador)

        # Mostrar nombre
        print("Nombre:", servicio.nombre)

        # Mostrar los demas atributos del servicio
        for atributo, valor in vars(servicio).items():

            if atributo not in ("identificador", "nombre"):

                nombre_atributo = atributo.replace("_", " ")

                print(f"{nombre_atributo.capitalize()}: {valor}")

    print("\n------------------------------------------")

# ==================================================
# 7. CREAR RESERVA
# ==================================================

def crear_reserva():

    print("\n========== CREAR RESERVA ==========")

    identificador = input(
        "Identificador de reserva: "
    ).strip()

    documento = input(
        "Documento del cliente: "
    ).strip()

    servicio_id = input(
        "Identificador del servicio: "
    ).strip()

    fecha_texto = input(
        "Fecha y hora (DD/MM/AAAA HH:MM): "
    ).strip()

    fecha = datetime.strptime(
        fecha_texto,
        "%d/%m/%Y %H:%M"
    )

    duracion = leer_decimal(
        "Duracion en horas: "
    )

    # Buscar servicio para determinar sus parametros.

    servicio = gestor.buscar_servicio(servicio_id)

    parametros = {}

    if isinstance(servicio, ReservaSala):

        parametros["personas"] = leer_entero(
            "Cantidad de personas: "
        )

    elif isinstance(servicio, AlquilerEquipo):

        parametros["cantidad"] = leer_entero(
            "Cantidad de equipos: "
        )

    elif isinstance(servicio, AsesoriaEspecializada):

        parametros["tema"] = input(
            "Tema de asesoria: "
        ).strip()

    descuento = leer_decimal(
        "Descuento (0 si no aplica): "
    )

    impuesto = leer_decimal(
        "Impuesto (0 si no aplica): "
    )

    reserva = gestor.crear_reserva(
        identificador,
        documento,
        servicio_id,
        fecha,
        duracion,
        parametros,
        descuento,
        impuesto
    )

    print("\nReserva creada correctamente.")

    print(reserva.obtener_resumen())


# ==================================================
# 8. CONSULTAR RESERVAS
# ==================================================

def consultar_reservas():

    print("\n========== RESERVAS REGISTRADAS ==========")

    reservas = gestor.listar_reservas()

    if len(reservas) == 0:

        print("No hay reservas registradas.")
        return

    print("Total de reservas:", len(reservas))

    for reserva in reservas:

        print(reserva.obtener_resumen())


# ==================================================
# 9. CONFIRMAR RESERVA
# ==================================================

def confirmar_reserva():

    print("\n========== CONFIRMAR RESERVA ==========")

    identificador = input(
        "Identificador de la reserva: "
    ).strip()

    gestor.confirmar_reserva(identificador)

    print("\nReserva confirmada correctamente.")


# ==================================================
# 10. CANCELAR RESERVA
# ==================================================

def cancelar_reserva():

    print("\n========== CANCELAR RESERVA ==========")

    identificador = input(
        "Identificador de la reserva: "
    ).strip()

    gestor.cancelar_reserva(identificador)

    print("\nReserva cancelada correctamente.")


# ==================================================
# 11. CONSULTAR RESUMEN GENERAL
# ==================================================

def consultar_resumen():

    print("\n========== RESUMEN GENERAL ==========")

    print(gestor.obtener_resumen_general())


# ==================================================
# 12. EJECUCION DEL MENU PRINCIPAL
# ==================================================

def iniciar_sistema():

    mostrar_encabezado()

    print("\nBienvenido al sistema Software FJ.")

    while True:

        mostrar_menu()

        opcion = input(
            "\nSeleccione una opcion: "
        ).strip()

        try:

            # OPCION 1
            if opcion == "1":

                registrar_cliente()

            # OPCION 2
            elif opcion == "2":

                registrar_servicio()

            # OPCION 3
            elif opcion == "3":

                consultar_clientes()

            # OPCION 4
            elif opcion == "4":

                consultar_servicios()

            # OPCION 5
            elif opcion == "5":

                crear_reserva()

            # OPCION 6
            elif opcion == "6":

                consultar_reservas()

            # OPCION 7
            elif opcion == "7":

                confirmar_reserva()

            # OPCION 8
            elif opcion == "8":

                cancelar_reserva()

            # OPCION 9
            elif opcion == "9":

                consultar_resumen()

            # OPCION 10
            elif opcion == "10":

                print("\nGracias por utilizar Software FJ.")

                print("Sistema finalizado correctamente.")

                break

            else:

                print("\nOpcion incorrecta.")

        except Exception as error:

            print("\nERROR AL EJECUTAR LA OPERACION")

            print("Detalle:", error)

             # Registrar el error en el archivo de logs.
            registrar_error(
             "Error al ejecutar una operacion del menu.",
             error
    )

        # Pausar para permitir visualizar los resultados.
        if opcion != "10":

            pausar()


# ==================================================
# 13. PUNTO DE ENTRADA DEL PROGRAMA
# ==================================================

if __name__ == "__main__":

    iniciar_sistema()
