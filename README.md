# Juego-de-la-serpiente
Juego clásico de celulares antiguos implementado en Python. Puedes jugarlo en tu PC.

## Como ejecutar?

### Versión ejecutable (.py)
bash/terminal
python juego.py

### 📋 Requisitos
- Se puede ejecutar en cualquier versión de python
- No necesita librerias externas (usa solo módulos y librería estándar de Python).

### 📌 Sobre el proyecto
- Notebook incluido: Documenta el proceso de desarrollo y pruebas.
- Además puedes cambiar el color del fondo y el tamaño del tablero:
    - **Para hacerlo:** Llama a la clase y agrega: 
    `juego = SnakeGame(width=800, height=600, color='blue')`
    - **Valores por defecto:**
        - `widht` -> Ancho del tablero (por defecto 500).
        - `height` -> Alto del tablero (por defecto 500).
        - `color` -> Color de fondo del tablero (por defecto 'green').
- Logica del juego:
  - **Movimiento:** La serpiente se controla con las teclas de dirección del teclado (`w`, `a`, `s`, `d`).
  - **Generación de comida:** La comida aparece en posiciones aleatorias dentro del área de juego.
  - **Colisiones:**
    - Si la serpiente choca contra los bordes del mapa, el juego termina.
    - Si la serpiente choca contra su propio cuerpo, también se termina la partida.
  - **Crecimiento:** Cada vez que la serpiente come, aumenta su longitud.
  - **Aumento de velocidad:** La velocidad de la serpiente incrementa ligeramente cada vez que come para aumentar la dificultad.
  - **Puntuación:** Se incrementa en 10 punto por cada comida consumida.
  