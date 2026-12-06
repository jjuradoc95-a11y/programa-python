"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 5: horas trabajadas en la semana y tipo de jornada.

Estudiante: Juan Ramón Jurado Castillo
Grupo: 213022A_2204
Programa: Ingeniería Industrial - UNAD

Qué hace mi programa:
    1. Guardo en una matriz las horas que trabajó cada persona
       de lunes a viernes.
    2. Con una función sumo las horas de la semana de cada persona
       usando un ciclo for.
    3. Si la persona pasa de 40 horas la marco como "Sobretiempo";
       si no, queda como "Horario estándar".
    4. Al final muestro un informe con el nombre, el total de horas
       y la clasificación de cada uno.
"""

# ------------------------------ Datos iniciales ------------------------------
# Cada fila es: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
HORAS_EQUIPO = [
    ["Ana Torres", 8, 8, 8, 8, 8],
    ["Carlos Ruiz", 9, 10, 8, 9, 9],
    ["Laura Gómez", 7, 6, 8, 7, 6],
    ["Miguel Díaz", 8.5, 9, 8, 8.5, 7],
]

LIMITE_HORAS = 40   # más de esto ya es sobretiempo


# --------------------------------- Funciones ---------------------------------
def calcular_total_horas(fila):
    """Suma las horas de lunes a viernes de una persona.

    La posición 0 de la fila es el nombre, por eso empiezo a sumar
    desde la posición 1.
    """
    total = 0
    for dia in range(1, len(fila)):
        total = total + fila[dia]
    return total


def clasificar_jornada(total_horas):
    """Devuelve el tipo de jornada según el total de horas de la semana."""
    if total_horas > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def evaluar_recurso(fila):
    """Calcula el total de horas de una persona y clasifica su jornada.

    Devuelve dos datos: el total de horas y la clasificación.
    """
    total = calcular_total_horas(fila)
    clasificacion = clasificar_jornada(total)
    return total, clasificacion


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de la semana."""
    print("=" * 52)
    print("      INFORME DE HORAS TRABAJADAS EN LA SEMANA")
    print("=" * 52)
    print(f"{'Nombre':<16}{'Total horas':>12}   {'Jornada'}")
    print("-" * 52)

    con_sobretiempo = 0
    for fila in matriz:
        nombre = fila[0]
        total, clasificacion = evaluar_recurso(fila)
        print(f"{nombre:<16}{total:>12.1f}   {clasificacion}")
        if clasificacion == "Sobretiempo":
            con_sobretiempo = con_sobretiempo + 1

    print("-" * 52)
    print(f"Personas revisadas: {len(matriz)}")
    print(f"Personas con sobretiempo: {con_sobretiempo}")
    print(f"Límite usado: más de {LIMITE_HORAS} horas = Sobretiempo")


# ----------------------------- Programa principal -----------------------------
mostrar_informe(HORAS_EQUIPO)
