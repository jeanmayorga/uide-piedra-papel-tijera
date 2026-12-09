# Diagrama de flujo

```mermaid
flowchart TD
    A([Inicio]) --> B[Mostrar reglas]
    B --> C[Mostrar menú y leer opción]
    C --> D{¿La opción es válida?}
    D -->|No| E[Mostrar mensaje de error]
    E --> C
    D -->|Sí| F{¿Eligió 0?}
    F -->|Sí| G([Fin])
    F -->|No| H[Generar jugada de la computadora]
    H --> I[Comparar las jugadas]
    I --> J[Mostrar las jugadas y el resultado]
    J --> C
```
