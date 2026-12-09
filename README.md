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
