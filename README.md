# Software FJ – Sistema de Gestión de Servicios y Reservas

## 1. Descripción del proyecto

Software FJ es una aplicación desarrollada en Python que permite gestionar clientes, servicios y reservas. Su propósito es facilitar el registro y la administración de los servicios ofrecidos, así como controlar las reservas y sus respectivos estados.

El sistema funciona mediante un menú interactivo en consola que permite al usuario realizar las diferentes operaciones de gestión.

## 2. Objetivo general

Desarrollar un sistema de gestión de servicios y reservas utilizando el lenguaje de programación Python, aplicando los principios de la programación orientada a objetos, el manejo de excepciones y el registro de eventos mediante logs.

## 3. Funcionalidades principales

El sistema permite:

- Registrar clientes.
- Consultar los clientes registrados.
- Registrar diferentes tipos de servicios.
- Consultar los servicios disponibles.
- Crear reservas.
- Consultar las reservas registradas.
- Confirmar reservas.
- Cancelar reservas.
- Consultar un resumen de la información del sistema.
- Registrar eventos y errores mediante archivos de log.

## 4. Tipos de servicios

El sistema contempla tres tipos de servicios:

- **Reserva de sala:** permite gestionar el servicio de reserva de espacios.
- **Alquiler de equipos:** permite gestionar el alquiler de equipos.
- **Asesoría especializada:** permite gestionar servicios de asesoría.

Cada tipo de servicio implementa su propio método para calcular los costos, aplicando los parámetros correspondientes de duración, descuento e impuesto.

## 5. Tecnologías utilizadas

- **Lenguaje:** Python.
- **Editor de código:** Visual Studio Code.
- **Control de versiones:** Git y GitHub.
- **Registro de eventos:** módulo logging de Python.

## 6. Estructura del proyecto

El proyecto está organizado en los siguientes módulos:

| Archivo o carpeta | Descripción |
|---|---|
| `main.py` | Contiene el menú principal y permite interactuar con el sistema. |
| `entidades.py` | Define las entidades y clases principales del sistema. |
| `clientes.py` | Gestiona la información y operaciones de los clientes. |
| `servicios.py` | Contiene las clases de servicios y sus cálculos de costos. |
| `reservas.py` | Gestiona las reservas y sus estados. |
| `excepciones.py` | Define las excepciones personalizadas y las funciones de registro de eventos y errores. |
| `gestor_sistema.py` | Coordina las operaciones de clientes, servicios y reservas. |
| `logs/` | Almacena el archivo de registro de eventos y errores. |

## 7. Programación orientada a objetos

En el desarrollo del proyecto se aplican diferentes principios de la programación orientada a objetos:

- **Abstracción:** permite definir estructuras generales para los servicios.
- **Encapsulamiento:** organiza y protege los atributos y comportamientos de las clases.
- **Herencia:** permite crear clases especializadas a partir de clases base.
- **Polimorfismo:** permite implementar comportamientos específicos para los diferentes tipos de servicios mediante la sobrescritura de métodos.

## 8. Gestión de costos

Los servicios cuentan con un método `calcular_costo()` que permite determinar el valor de acuerdo con la tarifa base y la duración.

El cálculo contempla:

1. Costo base según la tarifa y duración.
2. Aplicación del porcentaje de descuento.
3. Aplicación del porcentaje de impuesto sobre el subtotal después del descuento.
4. Redondeo del resultado a dos decimales.

## 9. Gestión de reservas

Las reservas permiten controlar las solicitudes realizadas por los clientes.

El sistema contempla los siguientes estados:

- **Pendiente:** reserva creada que todavía no ha sido confirmada.
- **Confirmada:** reserva aprobada.
- **Cancelada:** reserva que ha sido cancelada.

También se realizan validaciones para controlar las operaciones y evitar conflictos de horarios para un mismo servicio.

## 10. Manejo de excepciones y registro de eventos

El sistema implementa excepciones personalizadas para controlar situaciones que pueden afectar el funcionamiento de las operaciones.

Entre ellas se encuentran:

- `ErrorSistema`
- `DatosInvalidosError`
- `ClienteDuplicadoError`
- `ServicioNoDisponibleError`
- `ReservaInvalidaError`
- `OperacionNoPermitidaError`

Además, se utiliza el módulo `logging` de Python para registrar eventos y errores en el archivo:

`logs/sistema.log`

Este registro facilita el seguimiento de las operaciones y la identificación de posibles problemas durante la ejecución.

## 11. Instalación y ejecución

### Requisitos

- Tener Python instalado.
- Contar con Visual Studio Code o un editor compatible.

### Pasos para ejecutar el proyecto

1. Descargar o clonar el repositorio.
2. Abrir la carpeta `Software_FJ` en Visual Studio Code.
3. Verificar que los archivos del proyecto estén en la misma estructura indicada.
4. Abrir una terminal en la carpeta principal.
5. Ejecutar el siguiente comando:

```bash
python main.py
```

En algunos sistemas puede ser necesario utilizar:

```bash
python3 main.py
```

6. Utilizar las opciones del menú para interactuar con el sistema.

## 12. Verificación del funcionamiento

Durante el desarrollo se realizaron verificaciones de los módulos y de las principales operaciones del sistema, incluyendo la gestión de clientes, servicios, reservas, excepciones y funcionamiento general.

Estas verificaciones permitieron revisar el comportamiento de las funcionalidades implementadas.

## 13. Consideraciones

La información registrada durante la ejecución se mantiene en memoria. Por lo tanto, los datos no se conservan automáticamente cuando se cierra el programa.

El archivo de logs permite conservar el registro de los eventos y errores generados durante la ejecución.

## 14. Autoría

**Proyecto:** Software FJ – Sistema de Gestión de Servicios y Reservas.

**Desarrollado por:** Estudiante de Ingeniería de Sistemas.

**Institución:** Universidad Nacional Abierta y a Distancia (UNAD).

**Lenguaje de programación:** Python.