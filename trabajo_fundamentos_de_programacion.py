# Programa: Clasificación de compromiso
# Autor: Yonatan Cucanchon
# Curso: Fundamentos de Programación
# ==========================================

# Matriz con datos de sesiones
sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 15],
    ["C005", 80, 1]
]

# Función para calcular el compromiso
def calcular_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Informe final
print("===================================")
print(" INFORME DE COMPROMISO DE CLIENTES ")
print("===================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = calcular_compromiso(duracion, clics)

    print(f"Cliente: {id_cliente}")
    print(f"Clasificación: {clasificacion}")
    print("-----------------------------------")
