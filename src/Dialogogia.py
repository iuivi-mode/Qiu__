from VarMamis import *
import sys

def dialogo_formattr(text, font, maxi_size):
    """si el texto excede el tamaño de la caja de dialogo,hacer otra linea xd"""
    frases = text.split(' ')
    lineas_xd = []
    linea_actual = ""

    for palabra in frases:
        # si no pasa el tama;o maximo sigue
        test_line = linea_actual + palabra + " "
        if font.size(test_line)[0] < maxi_size:
            linea_actual = test_line
        else:
            # si se excede empezar desde la palabra q excedio
            lineas_xd.append(linea_actual)
            linea_actual = palabra + " "
    
    # agregar a la lista
    lineas_xd.append(linea_actual)
    return lineas_xd

class Dialog_Swipell:
    def __init__(self):
        self.activo_   = False
        self.mensajes  = []
        self.msg_start = 0
        self.msg_letras= 0
        self.velo      = 2
        
        self.caja_dialogo = pygame.Rect(
            padding_dialogo,
            RES[1] - TAMANO_DIALOGO - padding_dialogo,
            RES[0] - (2 * padding_dialogo),
            TAMANO_DIALOGO
        )
        
        self.msgs_fila = self.caja_dialogo.inflate(-2 * padding_dialogo,-2 * padding_dialogo)
        # Zona de mensaje
        self.fondo__ = pygame.Surface(self.caja_dialogo.size,pygame.SRCALPHA)
        self.fondo__.fill((0,0,0,140))
    
    def Cerrandy(self):
        self.activo_ = False
        
    def Iniciar_dlg(self,lista_msgs):
        self.mensajes = lista_msgs
        self.msg_start = 0
        self.msg_letras = 0
        self.activo_ = True
    
    def Avanzar(self):
        if not self.activo_:
            return
        
        msg_actual = self.mensajes[self.msg_start]
        if self.msg_letras < len(msg_actual) * self.velo:
            self.msg_letras = len(msg_actual) * self.velo # poder saltarse animacion texto si es muy largo ... xd
        else:
            self.msg_start += 1
            self.msg_letras = 0
            if self.msg_start >= len(self.mensajes):
                self.Cerrandy()                     # ocultar msg cuando acaben.
        
    def Eventukis(self,evento):
        if not self.activo_: return
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            self.Avanzar()
        if evento.type == pygame.MOUSEBUTTONDOWN and self.caja_dialogo.collidepoint(evento.pos):
            self.Avanzar()       
        
    def Dibuja_Dialog(self,pantalla):
        if self.activo_:
            pantalla.blit(self.fondo__,self.caja_dialogo.topleft)
            pygame.draw.rect(pantalla,(255,255,255),self.caja_dialogo,3)
            

    def Dibuja_Txt(self,pantalla,area_texto):
        # texto crudo
        msg_crudo_actual = self.mensajes[self.msg_start]
        msg_mostrar      = msg_crudo_actual[0:self.msg_letras // self.velo]

        # F0orMat3ooo
        formateos = dialogo_formattr(msg_mostrar,font,area_texto.width)
        y = area_texto.y
        for texton in formateos:
            mostrar_texton = font.render(texton,True,(255,255,255))
            pantalla.blit(mostrar_texton,(area_texto.x,y))
            y += font.get_linesize()
        
            
    def Updato(self):
        if self.activo_:
            self.msg_letras += 1 

class Dial_Basic0(Dialog_Swipell):
    def __init__(self):
        super().__init__()
        self.area_txt = self.caja_dialogo.inflate(-2 * padding_dialogo, -2 * padding_dialogo)
    def Dibuja_Dialog(self, pantalla):
        if not self.activo_: return
        super().Dibuja_Dialog(pantalla)
        self.Dibuja_Txt(pantalla,self.area_txt)

class Dial_Kawaii(Dialog_Swipell): # con foto =3 de quien habla y asi xd
    def __init__(self,ubi_f_kawaii):
        super().__init__()
        
        foto_weed = self.caja_dialogo.height * 0.8
        self.area_foto = pygame.Rect(
            self.caja_dialogo.x + padding_dialogo,
            self.caja_dialogo.y + (self.caja_dialogo.height - foto_weed) / 2,
            foto_weed,
            foto_weed
        )
        self.area_texto=pygame.Rect(
            self.area_foto.right + padding_dialogo,
            self.caja_dialogo.y + padding_dialogo,
            self.caja_dialogo.width - self.area_foto.width - (3 * padding_dialogo),
            self.caja_dialogo.height - (2 * padding_dialogo)
        )
        self.foto_img = pygame.image.load(ubi_f_kawaii).convert_alpha()
        self.foto_img = pygame.transform.scale(self.foto_img,self.area_foto.size)
    def Dibuja_Dialog(self, pantalla):
        if not self.activo_: return
        
        super().Dibuja_Dialog(pantalla)
        pantalla.blit(self.foto_img,self.area_foto)
        pygame.draw.rect(pantalla,(255,255,255),self.area_foto,2)

        self.Dibuja_Txt(pantalla,self.area_texto)

def DialogosSwippR_PRUEBa(pantalla,
                   
                   dialogo_size,
                   resolu,
                   fondo_render,
                   FPS,
                   lista_de_mensajes):
    """
    muestra mensajes en la caja de dialogo tipica
    """
    caja_dialogo = pygame.Rect(
    padding_dialogo,                                  
    resolu[1] - dialogo_size - padding_dialogo,  
    resolu[0] - (2 * padding_dialogo),# ancho
    dialogo_size # alto
)
    clock = pygame.time.Clock()
    
    # area del dialogo
    text_rect = pygame.Rect(
        caja_dialogo.x + padding_dialogo,
        caja_dialogo.y + padding_dialogo,
        caja_dialogo.width - (2 * padding_dialogo),
        caja_dialogo.height - (2 * padding_dialogo)
    )

    for mensaje_actual in lista_de_mensajes:
        conteo = 0  # lee desde el principio del mensaje 
        velo = 3
        mensaje_en_display = True

        while mensaje_en_display:
            clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                def avanzar_dialogo():
                    nonlocal conteo, mensaje_en_display
                    if conteo < velo * len(mensaje_actual):
                        conteo = velo * len(mensaje_actual)
                    else:
                        mensaje_en_display = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        avanzar_dialogo()
                # solo avanzart dialogo si das click en el area de dialogo🖱️
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if caja_dialogo.collidepoint(event.pos):
                        avanzar_dialogo()

            #avanzar dialogo
            if conteo < velo * len(mensaje_actual):
                conteo += 1
            
            #pantalla.blit(fondo_render, (0, 0))

            #Interfaz()
            
            superficie_dialogo = pygame.Surface((caja_dialogo.width, caja_dialogo.height), pygame.SRCALPHA)
            superficie_dialogo.fill((0, 0, 0, 153))
            pantalla.blit(superficie_dialogo, (caja_dialogo.x, caja_dialogo.y))
            pygame.draw.rect(pantalla, 'white', caja_dialogo, 3)

            texto_a_mostrar = mensaje_actual[0:conteo // velo]
            lineas_envueltas = dialogo_formattr(texto_a_mostrar, font, text_rect.width)
            
            y = text_rect.y
            for linea in lineas_envueltas:
                texto_renderizado = font.render(linea, True, (255, 255, 255))
                pantalla.blit(texto_renderizado, (text_rect.x, y))
                y += font.get_linesize()

            pygame.display.update()


