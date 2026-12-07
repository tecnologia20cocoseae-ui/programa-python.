"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 1: Nivel de compromiso de sesiones de clientes en una plataforma digital.
Estudiante: Emerson Ruiz Guzman - Grupo 213022_1138

Cada fila de la matriz tiene el formato:
[ID del cliente, Duración de la sesión (segundos), Número de clics]
"""

# Matriz inicial con 6 sesiones (el problema pide al menos 5)
SESIONES = [
    ["C001", 240, 12],   # Alto: duración > 180 y clics > 8
    ["C002", 45, 10],    # Bajo: duración < 60
    ["C003", 120, 5],    # Medio
    ["C004", 300, 2],    # Bajo: clics < 3
    ["C005", 181, 9],    # Alto: caso borde (justo por encima de los límites)
    ["C006", 180, 8],    # Medio: caso borde (180 y 8 NO superan el límite)
]

DURACION_ALTA = 180   # segundos
CLICS_ALTOS = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJOS = 3


def clasificar_compromiso(duracion, clics):
    """Retorna "Alto", "Bajo" o "Medio" según la duración y los clics de la sesión."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Procedimiento: recorre la matriz e imprime el ID y la clasificación de cada sesión."""
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}
    print("\n" + "=" * 52)
    print("     INFORME DE COMPROMISO DE SESIONES")
    print("=" * 52)
    print(f"{'ID cliente':<12}{'Duración (s)':>14}{'Clics':>8}{'Compromiso':>14}")
    print("-" * 52)
    for fila in sesiones:
        id_cliente, duracion, clics = fila[0], fila[1], fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        conteo[nivel] += 1
        print(f"{id_cliente:<12}{duracion:>14}{clics:>8}{nivel:>14}")
    print("-" * 52)
    print(f"Total de sesiones: {len(sesiones)}  |  Alto: {conteo['Alto']}"
          f"  Medio: {conteo['Medio']}  Bajo: {conteo['Bajo']}")


def leer_entero(mensaje):
    """Pide un número entero mayor o igual a 0 y repite hasta que el dato sea válido."""
    while True:
        dato = input(mensaje)
        if dato.isdigit():
            return int(dato)
        print("  Dato no válido. Escriba un número entero mayor o igual a 0.")


def registrar_sesion(sesiones):
    """Procedimiento: agrega una nueva sesión a la matriz con datos validados."""
    id_cliente = input("ID del cliente: ").strip()
    while id_cliente == "":
        print("  El ID no puede estar vacío.")
        id_cliente = input("ID del cliente: ").strip()
    duracion = leer_entero("Duración de la sesión (segundos): ")
    clics = leer_entero("Número de clics: ")
    sesiones.append([id_cliente, duracion, clics])
    print(f"Sesión registrada. Compromiso: {clasificar_compromiso(duracion, clics)}")


def menu():
    """Ciclo principal del programa."""
    opcion = ""
    while opcion != "3":
        print("\n--- MENÚ: COMPROMISO DE SESIONES ---")
        print("1. Mostrar informe de compromiso")
        print("2. Registrar una nueva sesión")
        print("3. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            mostrar_informe(SESIONES)
        elif opcion == "2":
            registrar_sesion(SESIONES)
        elif opcion == "3":
            print("Programa finalizado. ¡Gracias!")
        else:
            print("Opción no válida. Elija 1, 2 o 3.")


if __name__ == "__main__":
    menu()
