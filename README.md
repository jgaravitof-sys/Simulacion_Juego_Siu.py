# Siuu.Bross

Juego de plataformas 2D inspirado en fútbol donde controlas a CR7 para recoger el balón y anotar goles mientras esquivas obstáculos.

## Descripción

Siuu.Bross es un juego de plataformas desarrollado en Python usando Pygame. El jugador debe recoger el balón, evitar obstáculos y pinchos, y llegar hasta la portería para anotar gol y avanzar de nivel.

## Controles

- **Flechas ←/→**: Mover al jugador
- **Espacio**: Saltar
- **R**: Reiniciar nivel actual

## Características

- 4 niveles con dificultad progresiva
- Sistema de vidas (3 corazones)
- Física de salto y gravedad
- Música de fondo y efectos de sonido
- Obstáculos y pinchos que reinician el nivel
- Pantalla de Game Over con opción de reinicio

## Requisitos

- Python 3.x
- Pygame

## Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/tu-usuario/siuu-bross.git
cd siuu-bross
```

2. Instala Pygame:
```bash
pip install pygame
```

3. Asegúrate de tener las carpetas con los recursos:
```
├── Imagenes/
│   ├── fondo.png
│   ├── cr7.png
│   ├── balon.png
│   ├── porteria.png
│   ├── corazon.png
│   └── terror.png
└── Musica/
    ├── musica_fondo.mp3
    ├── sonido_balon.wav
    ├── sonido_gol.wav
    └── grito.mp3
```

4. Ejecuta el juego:
```bash
python main.py
```

## Objetivo del Juego

1. Recoge el balón (aparece como sprite en cada nivel)
2. Evita caer en pinchos o salir de la pantalla
3. Llega a la portería con el balón para anotar gol
4. Completa los 4 niveles sin perder las 3 vidas

## Tecnologías

- **Python 3**
- **Pygame** - Librería para desarrollo de videojuegos

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## Autor

Juan Felipe Garavito y 
Juan Fernando Fonseca
