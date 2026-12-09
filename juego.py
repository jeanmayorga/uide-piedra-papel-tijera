from logica import JUGADAS, SALIR, jugar_ronda, opcion_valida


def jugar():
    print("Piedra, papel o tijera")
    print("Piedra vence a tijera, tijera vence a papel y papel vence a piedra.")
    print("Si ambas jugadas son iguales, es un empate.")

    while True:
        print("\n1. Piedra   2. Papel   3. Tijera   0. Salir")
        opcion = input("Elige una opción: ").strip()

        if not opcion_valida(opcion):
            print("Opción inválida. Ingresa 0, 1, 2 o 3.")
            continue
        if opcion == SALIR:
            print("Gracias por jugar.")
            break

        computadora, resultado = jugar_ronda(opcion)
        print(f"Tú: {JUGADAS[opcion]} | Computadora: {JUGADAS[computadora]}")

        if resultado == "empate":
            print("Empate.")
        elif resultado == "jugador":
            print("Ganaste la ronda.")
        else:
            print("La computadora ganó la ronda.")


if __name__ == "__main__":
    jugar()
