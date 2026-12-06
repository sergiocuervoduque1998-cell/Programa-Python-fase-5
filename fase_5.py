# Sergio Cuervo Duque 
# Grupo: 213022_275 
# Programa: Ingeniería electrónica  
# Código fuente: autoría propia 
# Fase 5 - Evaluacion Final POA


# Problema 1: Clasificacion del nivel de compromiso de sesiones

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


def ingresar_datos_sesiones():

    ids_clientes = [101, 102, 103, 104, 105, 106]

    sesiones = []

    print("\nINGRESO DE DATOS DE LAS SESIONES")
    print("--------------------------------")

    for cliente in ids_clientes:

        print("\nCliente ID:", cliente)

        duracion = int(input(
            "Ingrese la duracion de la sesion en segundos: "
        ))

        clics = int(input(
            "Ingrese el numero de clics realizados: "
        ))

        sesiones.append([cliente, duracion, clics])

    return sesiones


def mostrar_informe(matriz):

    print("\nINFORME DE NIVEL DE COMPROMISO")
    print("--------------------------------")

    print("{:<15} {:<20}".format(
        "ID del cliente", "Clasificacion"
    ))

    print("--------------------------------")

    for sesion in matriz:

        cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)

        print("{:<15} {:<20}".format(cliente, nivel))


# Programa principal

sesiones = ingresar_datos_sesiones()

mostrar_informe(sesiones)
