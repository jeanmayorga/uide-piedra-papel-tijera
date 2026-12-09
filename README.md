# Piedra, papel o tijera

Juego de consola para el Aprendizaje Autónomo 2 de Lógica de Programación. Retoma el diseño del Autónomo 1. Una persona juega contra la computadora.

## Entorno de desarrollo

Hace falta Python 3. El juego usa la biblioteca estándar y se puede ejecutar desde la terminal de cualquier editor.

```bash
python3 --version
python3 juego.py
```

## Diseño y avance inicial

El [diagrama de flujo](diagramas/flujo.md) sigue la secuencia de una ronda, desde la entrada hasta el resultado. El [diagrama de arquitectura](diagramas/arquitectura.md) muestra las tres partes del programa.

| Archivo | Responsabilidad |
| --- | --- |
| `juego.py` | Muestra las reglas y el menú, pide una opción y presenta el resultado. |
| `logica.py` | Valida la opción y aplica las reglas para encontrar al ganador. |
| `computadora.py` | Elige una jugada al azar. |

Usa `1` para piedra, `2` para papel, `3` para tijera o `0` para salir. Piedra gana a tijera, tijera gana a papel y papel gana a piedra. Si las jugadas coinciden, es un empate.

## Versión final

El bucle `while` vuelve al menú después de una ronda o de una entrada inválida. Las condiciones identifican cuándo salir y quién gana. Por ejemplo, si eliges `1` y la computadora devuelve `3`, la lógica reconoce la combinación piedra contra tijera como victoria del jugador.

El marcador empieza en cero para cada lado. Quien gana una ronda suma un punto. Un empate conserva el marcador, y al salir se muestra el total de la partida.

Se comprobó la comparación de las nueve combinaciones posibles, el rechazo de opciones inválidas, el marcador después de una victoria, un empate y una derrota, y la salida con `0`.
