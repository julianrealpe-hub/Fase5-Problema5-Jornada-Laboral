# Fase 5 - Evaluación Final POA
# Problema 5 - Jornada laboral

# Matriz de trabajadores
trabajadores = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Andres", 9, 9, 9, 9, 9],
    ["Maria", 6, 6, 6, 6, 6],
    ["Pedro", 8, 9, 8, 9, 8]
]

# Función para calcular y clasificar la jornada
def calcular_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion

# Mostrar los resultados
print("INFORME DE JORNADA LABORAL")

for trabajador in trabajadores:
    nombre = trabajador[0]
    horas = trabajador[1:]

    total, clasificacion = calcular_jornada(horas)

    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("------------------------------")
