# Diagrama de flujo

```mermaid
flowchart TD
    A([Inicio]) --> B[Mostrar reglas]
    B --> K[Iniciar marcador en 0 a 0]
    K --> C[Mostrar menú y leer opción]
    C --> D{¿La opción es válida?}
    D -->|No| E[Mostrar mensaje de error]
    E --> C
    D -->|Sí| F{¿Eligió 0?}
    F -->|Sí| L[Mostrar marcador final]
    L --> G([Fin])
    F -->|No| H[Generar jugada de la computadora]
    H --> I[Comparar las jugadas]
    I --> M{¿Quién ganó?}
    M -->|Jugador| N[Sumar un punto al jugador]
    M -->|Computadora| O[Sumar un punto a la computadora]
    M -->|Empate| J[Mostrar jugadas, resultado y marcador]
    N --> J
    O --> J
    J --> C
```
