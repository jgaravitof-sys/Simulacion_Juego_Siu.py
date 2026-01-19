import pygame
import sys
import time

pygame.init()

# Configuración de pantalla
ANCHO, ALTO = 800, 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Siuu.Bross")

# Colores
BLANCO = (255, 255, 255)
GRIS = (120, 120, 120)
NEGRO = (0, 0, 0)
ROJO = (200, 0, 0)
ROJO_OSCURO = (150, 0, 0)

# Reloj
clock = pygame.time.Clock()
FPS = 60

# Física
gravedad = 0.8
salto_fuerza = -12

# Jugador
jugador = pygame.Rect(50, 300, 40, 60)
velocidad_x = 5
velocidad_y = 0
en_el_suelo = False

# Vidas
vidas = 3

# Cargar música y sonidos
pygame.mixer.music.load("Musica/musica_fondo.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

sonido_balon = pygame.mixer.Sound("Musica/sonido_balon.wav")
sonido_gol = pygame.mixer.Sound("Musica/sonido_gol.wav")

sonido_grito = pygame.mixer.Sound("Musica/grito.mp3")

# Cargar imágenes
img_fondo = pygame.image.load("Imagenes/fondo.png")
img_fondo = pygame.transform.scale(img_fondo, (ANCHO, ALTO))

img_jugador = pygame.image.load("Imagenes/cr7.png")
img_jugador = pygame.transform.scale(img_jugador, (40, 60))

img_balon = pygame.image.load("Imagenes/balon.png")
img_balon = pygame.transform.scale(img_balon, (20, 20))

img_porteria = pygame.image.load("Imagenes/porteria.png")
img_porteria = pygame.transform.scale(img_porteria, (50, 60))

img_corazon = pygame.image.load("Imagenes/corazon.png")
img_corazon = pygame.transform.scale(img_corazon, (30, 30))

img_terror = pygame.image.load("Imagenes/terror.png")
img_terror = pygame.transform.scale(img_terror, (ANCHO, ALTO))

# Fuentes
fuente_grande = pygame.font.SysFont(None, 60)
fuente_pequena = pygame.font.SysFont(None, 28)

# Botones
boton_fuente = pygame.font.SysFont(None, 40)
def dibujar_boton(texto, x, y, w, h):
    raton = pygame.mouse.get_pos()
    rect = pygame.Rect(x, y, w, h)
    color = ROJO_OSCURO if rect.collidepoint(raton) else ROJO
    pygame.draw.ellipse(pantalla, color, rect)
    texto_surf = boton_fuente.render(texto, True, BLANCO)
    pantalla.blit(texto_surf, (x + w//2 - texto_surf.get_width()//2, y + h//2 - texto_surf.get_height()//2))
    return rect

# Niveles
niveles = [
    {
        "balon": pygame.Rect(300, 320, 20, 20),
        "porteria": pygame.Rect(730, 300, 50, 60),
        "obstaculos": [
            pygame.Rect(200, 340, 100, 20),
            pygame.Rect(400, 260, 20, 80),
            pygame.Rect(500, 300, 120, 20),
        ],
        "pinchos": [
            pygame.Rect(240, 320, 20, 20),
            pygame.Rect(560, 280, 20, 20),
        ] + [pygame.Rect(x, ALTO - 20, 20, 20) for x in range(200, ANCHO, 20)]
    },
    {
    "balon": pygame.Rect(100, 320, 20, 20),
    "porteria": pygame.Rect(730, 300, 50, 60),
    "obstaculos": [
        pygame.Rect(150, 340, 80, 20),
        pygame.Rect(280, 300, 80, 20),
        pygame.Rect(410, 260, 80, 20),
        pygame.Rect(540, 300, 100, 20),
        pygame.Rect(680, 340, 80, 20),
    ],
    "pinchos": [
        pygame.Rect(190, 320, 20, 20),
        pygame.Rect(320, 280, 20, 20),
        pygame.Rect(450, 240, 20, 20),
        pygame.Rect(580, 280, 20, 20),
    ] + [pygame.Rect(x, ALTO - 20, 20, 20) for x in range(0, ANCHO, 20) if x < 20 or x > 100]
    },
    {
        "balon": pygame.Rect(100, 320, 20, 20),
        "porteria": pygame.Rect(730, 300, 50, 60),
        "obstaculos": [
            pygame.Rect(200, 340, 100, 20),
            pygame.Rect(350, 280, 100, 20),
            pygame.Rect(500, 240, 100, 20),
        ],
        "pinchos": [
            pygame.Rect(240, 320, 20, 20),
            pygame.Rect(390, 260, 20, 20),
            pygame.Rect(540, 220, 20, 20),
        ]+ [pygame.Rect(x, ALTO - 20, 20, 20) for x in range(0, ANCHO, 20) if x < 20 or x > 100]
    },
    {
        "balon": pygame.Rect(100, 320, 20, 20),
        "porteria": pygame.Rect(730, 300, 50, 60),
        "obstaculos": [
            pygame.Rect(150, 340, 100, 20),
            pygame.Rect(300, 300, 100, 20),
            pygame.Rect(450, 260, 100, 20),
            pygame.Rect(600, 220, 100, 20),
        ],
        "pinchos": [
            pygame.Rect(190, 320, 20, 20),
            pygame.Rect(340, 280, 20, 20),
            pygame.Rect(490, 240, 20, 20),
            pygame.Rect(640, 200, 20, 20),
        ]+ [pygame.Rect(x, ALTO - 20, 20, 20) for x in range(0, ANCHO, 20) if x < 20 or x > 100]
    }
]

nivel_actual = 0
mensaje = ""
balon_tomado = False
esperando_next = False
juego_terminado = False
game_over_estado = False

def cargar_nivel(n):
    global jugador, velocidad_y, balon_tomado, mensaje, esperando_next
    jugador.x, jugador.y = 50, 300
    velocidad_y = 0
    balon_tomado = False
    mensaje = ""
    esperando_next = False
    global balon, porteria, obstaculos, pinchos
    balon = niveles[n]["balon"].copy()
    porteria = niveles[n]["porteria"]
    obstaculos = niveles[n]["obstaculos"]
    pinchos = niveles[n]["pinchos"]

def colisiona(rect):
    return any(rect.colliderect(obs) for obs in obstaculos)

def colisiona_pinchos(rect):
    return any(rect.colliderect(p) for p in pinchos)

def perder_vida():
    global vidas
    vidas -= 1
    if vidas <= 0:
        game_over()
    else:
        cargar_nivel(nivel_actual)

def game_over():
    global game_over_estado
    game_over_estado = True

def reiniciar_juego():
    global vidas, nivel_actual, game_over_estado, juego_terminado
    vidas = 3
    nivel_actual = 0
    game_over_estado = False
    juego_terminado = False
    cargar_nivel(nivel_actual)

cargar_nivel(nivel_actual)

# Bucle principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_r:
                cargar_nivel(nivel_actual)
            if esperando_next:
                sonido_gol.stop()
                nivel_actual += 1
                if nivel_actual < len(niveles):
                    cargar_nivel(nivel_actual)
                else:
                    mensaje = ""
                    jugador.x = -100
                    esperando_next = False
                    juego_terminado = True
                    mostrar_terror = True
                    sonido_grito.play()

        if evento.type == pygame.MOUSEBUTTONDOWN:
            if game_over_estado:
                if dibujar_boton("Volver a jugar", ANCHO//2 - 100, ALTO//2 + 40, 200, 50).collidepoint(evento.pos):
                    reiniciar_juego()
            if juego_terminado:
                if dibujar_boton("Reiniciar juego", ANCHO//2 - 100, ALTO//2 + 40, 200, 50).collidepoint(evento.pos):
                    reiniciar_juego()

    teclas = pygame.key.get_pressed()
    dx = 0

    if not game_over_estado and not juego_terminado:
        if teclas[pygame.K_LEFT]:
            dx = -velocidad_x
        if teclas[pygame.K_RIGHT]:
            dx = velocidad_x

        if teclas[pygame.K_SPACE] and en_el_suelo:
            velocidad_y = salto_fuerza
            en_el_suelo = False

        if not esperando_next:
            jugador.x += dx

            if jugador.left < 0:
                jugador.left = 0
            if jugador.right > ANCHO:
                jugador.right = ANCHO

            if colisiona(jugador):
                jugador.x -= dx

            velocidad_y += gravedad
            jugador.y += velocidad_y

            if jugador.top < 0:
                jugador.top = 0
                velocidad_y = 0

            en_el_suelo = False
            while colisiona(jugador):
                jugador.y -= 1
                velocidad_y = 0
                en_el_suelo = True

            if jugador.bottom >= ALTO:
                jugador.bottom = ALTO
                velocidad_y = 0
                en_el_suelo = True

            if jugador.top > ALTO or colisiona_pinchos(jugador):
                perder_vida()

            if jugador.colliderect(balon) and not balon_tomado:
                balon_tomado = True
                sonido_balon.play()

            if balon_tomado:
                balon.x = jugador.x + 10
                balon.y = jugador.y + 30

            if jugador.colliderect(porteria) and balon_tomado:
                sonido_gol.play()
                mensaje = "¡GOOOOOOOOL!"
                esperando_next = True

    pantalla.blit(img_fondo, (0, 0))

    if not game_over_estado:
        pantalla.blit(img_jugador, (jugador.x, jugador.y))
        pantalla.blit(img_balon, (balon.x, balon.y))
        pantalla.blit(img_porteria, (porteria.x, porteria.y))

        for obs in obstaculos:
            pygame.draw.rect(pantalla, GRIS, obs)
            pygame.draw.rect(pantalla, NEGRO, obs, 2)

        for p in pinchos:
            puntos = [(p.x, p.bottom), (p.x + p.width // 2, p.top), (p.right, p.bottom)]
            pygame.draw.polygon(pantalla, ROJO, puntos)
            pygame.draw.polygon(pantalla, NEGRO, puntos, 2)

        if mensaje:
            texto = fuente_grande.render(mensaje, True, NEGRO)
            pantalla.blit(texto, (ANCHO // 2 - texto.get_width() // 2, 30))

        if esperando_next:
            texto2 = fuente_pequena.render("Presiona cualquier tecla para pasar de nivel", True, GRIS)
            pantalla.blit(texto2, (ANCHO // 2 - texto2.get_width() // 2, 100))

        texto_nivel = fuente_pequena.render(f"Nivel {nivel_actual + 1}", True, NEGRO)
        pantalla.blit(texto_nivel, (10, 10))

        for i in range(vidas):
            pantalla.blit(img_corazon, (ANCHO - 35*(i+1), 10))

    if game_over_estado:
        pantalla.fill(NEGRO)
        texto = fuente_grande.render("¡GAME OVER!", True, ROJO)
        pantalla.blit(texto, (ANCHO // 2 - texto.get_width() // 2, ALTO // 2 - 60))
        dibujar_boton("Volver a jugar", ANCHO//2 - 100, ALTO//2 + 40, 200, 50)

    if juego_terminado:
        if mostrar_terror:
            pantalla.blit(img_terror, (0, 0))

    pygame.display.flip()
    clock.tick(FPS)
