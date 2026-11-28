
# Problema 1: Evaluacion del nivel de compromiso
# Curso: Fundamentos de Programacion
# Codigo: 213022

# Matriz con los datos de las sesiones:
# [ID del cliente, duracion en segundos, numero de clics]

sesiones = [
    [1001, 250, 12],
    [1002, 45, 2],
    [1003, 120, 6],
    [1004, 200, 5],
    [1005, 50, 10]
]


# Funcion para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Funcion para generar el informe
def generar_informe(matriz):

    print("\n==========================================")
    print(" INFORME DE COMPROMISO DE LOS CLIENTES")
    print("==========================================")
    print("{:<15} {:<20}".format("ID CLIENTE", "CLASIFICACION"))
    print("------------------------------------------")

    for sesion in matriz:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(
            duracion, clics
        )

        print("{:<15} {:<20}".format(
            id_cliente, clasificacion
        ))

    print("==========================================")


# Programa principal
generar_informe(sesiones)
