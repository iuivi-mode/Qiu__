import pygame, random, math

pygame.init()

# Boilerplate Pantalla
RES = (750,750)

TAMANO_DIALOGO = RES[1] // 3
PANTALLA = pygame.display.set_mode(RES)
CLOKR = pygame.time.Clock()
FPS = 60
pygame.display.set_caption(f"JuegoDeLaVida (DOOMiFY) {CLOKR.get_fps() :.1f}")

# paleta y fuente juego
fonti = './Assets/DepartureMonoNerdFont-Regular.otf' 
font = pygame.font.Font(fonti,24)
padding_dialogo = 20
GRIS =(10,10,10)
VERDE_VALLE = (155,250,42)

# loop del juego
MSGS = ["Hola!",
        "para comenzar simulacion presione ENTER...",
        "Detenga la simulacion con ESPACIO",
        "Genera patrones random con r",
        "Limpia la pantalla con q"]
jugando_= True
delta = 0
fondo_negro = pygame.Surface(RES)

#añadiendo celdas GoL
cell_tamano = 50

# de angulo a radiente(radiente es un valor que le agrada mas a la compu xd)
RADNT = (math.pi / 180)
PI2   = 2 * math.pi

# RAYCASTER
FOV            = 94 * RADNT  # math.pi / 3 # campo de vista(Field of View)
MEDIO_FOV      = FOV / 2
RAY_RES        = 12
NUM_RAYS       = RES[0] // RAY_RES
MEDIO_NUM_RAYS = NUM_RAYS / 2
DELTA_ANGUL    = FOV / NUM_RAYS
PROFU_MAX      = 30

