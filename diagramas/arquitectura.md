# Arquitectura del programa

```mermaid
flowchart LR
    jugador([Jugador]) -->|Opción| interfaz[Interfaz<br/>juego.py]
    interfaz -->|Menú, jugadas y resultado| jugador
    interfaz -->|Entradas de cada ronda| logica[Lógica del juego<br/>logica.py]
    logica -->|Validación y resultado| interfaz
    logica -->|Solicita una jugada| pc[Generador de jugada<br/>computadora.py]
    pc -->|Piedra, papel o tijera| logica
```
