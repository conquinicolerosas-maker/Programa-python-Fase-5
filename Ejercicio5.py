#
# Calculo de horas trabajadas por equipo 
#

def clasificador_jornada(total_horas):
    "Función que calcula la clasificación según las horas trabajadas"
    if total_horas > 40:
       return "Sobretiempo"
    else:
        return "Horario Estándar"
    
def calcular_horas_semanales(matriz):
    "Función que procesa la matriz y muestra los resultados"
    print("=== REPORTE DE HORAS SEMANALES ===\n")

    for recurso in matriz:
        nombre = recurso[0]
        horas = recurso[1:] # tomamos solo las horas (lunes a viernes)
        total = sum(horas)
        clasificación = clasificador_jornada(total)

        print(f"Recurso: {nombre}")
        print(f"Total horas: {total} horas")
        print(f"Jornada: {clasificación}")
        print("-" * 40)

# Matriz de Datos (4 recursos)

matriz_horas = [
    ["Ana López", 8, 9, 8, 10,7],                
    ["Carlos Mendoza", 8, 8, 8, 8, 8],
    ["Laura Ramírez", 9, 8, 7, 9, 11],
    ["José Martínez", 7, 8, 6, 8, 7]
]

# Ejecutar el programa
calcular_horas_semanales(matriz_horas)
