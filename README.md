# Simulador Lógico de FNaF 1 (Terminal Edition)

[🎬 Ver demostración en video del código funcionando aquí]

https://youtu.be/MjUzZTVWNJg

Un simulador basado en texto que recrea la lógica interna, matemáticas y mecánicas de supervivencia de **Five Nights at Freddy's 1**. 

Este proyecto fue construido sin el uso de motores gráficos (como Unity o Clickteam) ni librerías visuales (como Pygame). El objetivo de este proyecto es demostrar el dominio del **Backend y la Arquitectura de Sistemas**, ejecutando el núcleo lógico del juego (IA, RNG, máquinas de estado y Game Loop) puramente a través de la consola de Python.

## ⚙️ Características y Mecánicas Implementadas

* **Game Loop por Turnos:** El tiempo avanza (12 AM a 6 AM) basado en las acciones del jugador, simulando el paso de las horas.
* **Gestión de Recursos (Energía):** La batería comienza en 100% y se drena dinámicamente al usar el monitor o cerrar las puertas.
* **Inteligencia Artificial (RNG):** 
  * Recreación de los niveles de IA (0-20) que escalan según la noche.
  * **Freddy Fazbear:** Se mueve en las sombras y ataca si la puerta derecha está abierta.
  * **Bonnie & Chica:** Probabilidades de movimiento calculadas por turnos, aumentando agresividad a las 2, 3 y 4 AM.
  * **Foxy:** Sistema de fases (0 a 4) en la Pirate Cove. Golpear su puerta cerrada drena un 10% extra de batería.
* **Eventos Especiales:** 
  * Easter Egg de Golden Freddy (0.001% de probabilidad en la cámara 2B) con mecánica de defensa real (levantar el monitor).
  * Secuencia de apagón (Caja de música y jumpscare de Freddy) si la energía llega a 0%.
* **Custom Night:** Sistema preparado para configurar manualmente la IA de los animatrónicos.

## 🚀 Cómo Jugar

1. Asegúrate de tener **Python 3.x** instalado en tu computadora.
2. Descarga el archivo `Simulador de FNaF 1.py`.
3. Abre tu terminal o consola de comandos y ejecuta el script:
   ```bash
   python "Simulador de FNaF 1.py"

Controles: Durante tu turno, escribe una de las siguientes acciones cuando el juego te lo pida:

mirar cámaras (Abre el monitor, drena 5% de energía, te permite seleccionar qué cámara ver).

cerrar puertas / usar puertas (Te pregunta si quieres cerrar la izquierda o derecha, drena 8% de energía).

no hacer nada (Avanza el turno conservando la mayor cantidad de energía posible, drena 1%).

🛠️ Notas del Desarrollador
La arquitectura completa de este código, el ruteo de las cámaras y la matemática detrás de las probabilidades de la IA fueron estructuradas por mí. Utilicé Inteligencia Artificial como herramienta de apoyo (asistente de código) para agilizar la escritura de funciones y bloques repetitivos, asegurándome de comprender y dominar cada línea del script final.
