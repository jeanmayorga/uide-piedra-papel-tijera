from computadora import elegir_jugada

JUGADAS = {"1": "Piedra", "2": "Papel", "3": "Tijera"}
SALIR = "0"


def opcion_valida(opcion):
    return opcion == SALIR or opcion in JUGADAS


def resultado_ronda(jugador, computadora):
    if jugador == computadora:
        return "empate"

    # El primer elemento de cada par vence al segundo.
    victorias = {("1", "3"), ("2", "1"), ("3", "2")}
    if (jugador, computadora) in victorias:
        return "jugador"
    return "computadora"


def jugar_ronda(jugador):
    computadora = elegir_jugada(tuple(JUGADAS))
    return computadora, resultado_ronda(jugador, computadora)
