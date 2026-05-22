# Programa para clasificar el nivel de compromiso de clientes

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Matriz con los datos de las sesiones
sesiones = [
    ["C001", 240, 12],
    ["C002", 45, 2],
    ["C003", 150, 6],
    ["C004", 300, 10],
    ["C005", 80, 4]
]

# Mostrar resultados
print("INFORME DE CLASIFICACIÓN DE COMPROMISO")
print("--------------------------------------")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    nivel = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente,
          "| Duración:", duracion,
          "| Clics:", clics,
          "| Nivel:", nivel)

input("\nPresiona Enter para salir...")