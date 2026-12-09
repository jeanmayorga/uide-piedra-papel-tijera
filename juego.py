from logica import JUGADAS, SALIR, jugar_ronda, opcion_valida


def jugar():
    print("Piedra, papel o tijera")
    print("Piedra vence a tijera, tijera vence a papel y papel vence a piedra.")
    print("Si ambas jugadas son iguales, es un empate.")
    puntos_jugador = 0
    puntos_computadora = 0

    while True:
        print("\n1. Piedra   2. Papel   3. Tijera   0. Salir")
        opcion = input("Elige una opción: ").strip()

        if not opcion_valida(opcion):
            print("Opción inválida. Ingresa 0, 1, 2 o 3.")
            continue
        if opcion == SALIR:
            print(f"Marcador final: tú {puntos_jugador} | computadora {puntos_computadora}")
            print("Gracias por jugar.")
            break

        computadora, resultado = jugar_ronda(opcion)
        print(f"Tú: {JUGADAS[opcion]} | Computadora: {JUGADAS[computadora]}")

        if resultado == "empate":
            print("Empate.")
        elif resultado == "jugador":
            puntos_jugador += 1
            print("Ganaste la ronda.")
        else:
            puntos_computadora += 1
            print("La computadora ganó la ronda.")

        print(f"Marcador: tú {puntos_jugador} | computadora {puntos_computadora}")


if __name__ == "__main__":
    jugar()
