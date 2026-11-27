"""
Fase 5 - Evaluacion Final POA
Curso: Fundamentos de Programacion - Codigo 213022
Problema 5: Horas trabajadas por un equipo durante la semana.
Matriz: Fundamentos de programacion, Lunes, Martes, Miercoles, Jueves, Viernes]
Regla: total > 40 -> "Sobretiempo"; en caso contrario -> "Horario estandar".
"""
 
# Matriz con 4 recursos y las horas trabajadas cada dia (valores numericos).
# Columnas: Nombre | Lunes | Martes | Miercoles | Jueves | Viernes
matriz_horas = [
    ["Ana",     8, 8, 8, 8, 8],
    ["Carlos",  9, 9, 8, 9, 8],
    ["Maria",   8, 8, 9, 8, 8],
    ["Luis",    7, 8, 7, 8, 7],
]
 
 
def calcular_total_y_clasificacion(horas_semana):
    """Calcula el total semanal y clasifica la jornada laboral.
 
    horas_semana: lista con las 5 horas diarias (Lunes a Viernes).
    Retorna: (total_horas, clasificacion)
    """
    total = 0
    for horas_dia in horas_semana:
        total += horas_dia
 
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"
    return total, clasificacion
 
 
def main():
    print("REPORTE SEMANAL DE HORAS TRABAJADAS")
    print("-" * 55)
    print(f"{'Recurso':<12}{'Total horas':<14}{'Clasificacion'}")
    print("-" * 55)
 
    for fila in matriz_horas:
        nombre = fila[0]
        horas_semana = fila[1:]  # Lunes a Viernes
        total, clasificacion = calcular_total_y_clasificacion(horas_semana)
        print(f"{nombre:<12}{total:<14}{clasificacion}")
 
    print("-" * 55)
 
 
if __name__ == "__main__":
    main()
