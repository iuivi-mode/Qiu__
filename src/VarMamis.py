import pygame, random, math,sys,os
pygame.init()

# Boilerplate Pantalla
RES                 = (750,750)
RES_MITADES         = (RES[0] / 2, RES[1] / 2)
TAMANO_DIALOGO      = RES[1] // 3
PANTALLA            = pygame.display.set_mode(RES)
PANTALLA_MITAD_WEED = RES[0] // 2
PANTALLA_MITAD_HIGH = RES[1] // 2

CLOKR               = pygame.time.Clock()
FPS                 = 60


# paleta y fuente juego
fonti               = './Assets/DepartureMonoNerdFont-Regular.otf' 
font                = pygame.font.Font(fonti,24)
padding_dialogo     = 20

# colores
GRIS                = (50,50,45)
VERDE_VALLE         = (155,250,42)
BORDER_MAPA         = (15,190,254)
BLANCO_ALPHA        = (255,255,255,255)
TRANSPARETE_ALV     = (0,0,0,0)
PAUSA_NARA_ALPHA_MED= (190,160,20,190)
NEGRO_ALPHA_MED     = (0,0,0,150)
PISO                = (0,23,23,130)

# loop del juego
# estos mensajes seria preferibles tenerlos en un json y crear un metodo
# con el cual dependiendo de la situacion se anexe el diccionario de su seccion de dialogo
MSGS                = ["Hola!",
                        "presiona 'm' para ver donde te encuentras en el mapa y ver la simulacion",
                        "comenzar simular terreno con 'c' , Deten la simulacion con x...",
                        "Genera patrones random con 'r'",
                        "Limpia la pantalla con 'q'",
                        "Muevete con ↑ ↓ ← → ",
                        "info con 'e' ..."
                        ]

jugando_             = True
delta                = 0
fondo_negro          = pygame.Surface(RES)

#añadiendo celdas GoL
cell_tamano          = 28

# de angulo a radiente(radiente es un valor que le agrada mas a la compu xd)
RADNT                = (math.pi / 180)
PI2                  = 2 * math.pi

# RAYCASTER
FOV                  =  math.pi / 3# 60 * RADNT  # # campo de vista(Field of View)
MEDIO_FOV            = FOV / 2
RAY_RES              = 2
NUM_RAYS             = RES[0] // RAY_RES
MEDIO_NUM_RAYS       = NUM_RAYS / 2
DELTA_ANGUL          = FOV / NUM_RAYS
PROFU_MAX            = 30
ESCALA               = RES[0] // NUM_RAYS
PANTALLA_DIST        = PANTALLA_MITAD_WEED / math.tan(MEDIO_FOV)

# ZONA DE TEXTURAS]
TAMANO_TEXTURA       = 48
TAMANO_MITAD_TEXTURA = TAMANO_TEXTURA // 2


