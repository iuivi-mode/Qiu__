# from Buttoneria import *
from Dialogogia import *
from ConwayMapYMiniMap import Simulatio , Mapaa, MiniMapa_GUI
from Jogador import Jugador
from RayCastrr import RayCastaman
from TexObjRender import ObjTexturizadRndr
from Ambiance import SoundVibR
from _7Upject import Sprite7up
    

class Gameo:
    def __init__(self):
        pygame.init()
        self.pantalla = PANTALLA
        self.clock = CLOKR
        self.jugando = True
        self.fps = FPS

        self.simula = Simulatio(RES, cell_tamano)
        self.mapa = Mapaa(self.simula.Auto_Mapa())
        self.obsrvr = Jugador()
        self.textuRend = ObjTexturizadRndr(self)
        self.ray_ca = RayCastaman(self.obsrvr, self.mapa,self.textuRend)
        self.vibR = SoundVibR(self)
        self.vibR.Foreva()

        self.state_of_tha_chatt = Dialog_Swipell()                              # Iniciando Objetos
    
        self.mostrar_minimapa = True
        self.minimapa = MiniMapa_GUI(self.mapa, self.obsrvr, 'BoRi', padding=40)
        
        self.estados_juego = 'EN_VIVO'
        
        self.sodas = [
            Sprite7up(self,pos=(7,2),escala=3.5,ubi='./Assets/texturas/7UPs/pepsi.png'),
            Sprite7up(self,pos=(3,12),escala=3.5,ubi='./Assets/texturas/7UPs/trash.png')
        ]
        

    def INTERACCIONES_EVENTUALIS(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.jugando = False
            
            self.state_of_tha_chatt.Eventukis(evento)                          # Dialogo                   
            if evento.type == pygame.KEYUP:
                if evento.key == pygame.K_ESCAPE:

                    if self.estados_juego == 'EN_VIVO':
                        self.estados_juego = 'PAUSA'
                    elif self.estados_juego == 'PAUSA':
                        self.estados_juego = 'EN_VIVO'
            
            if self.estados_juego == 'EN_VIVO':                                # solo si se esta jugando
                if evento.type == pygame.MOUSEBUTTONDOWN:
                    mouse_ubi = pygame.mouse.get_pos()
                    if self.mostrar_minimapa and self.minimapa.rect.collidepoint(mouse_ubi):
                        mini_x = mouse_ubi[0] - self.minimapa.pos[0]
                        mini_y = mouse_ubi[1] - self.minimapa.pos[1]
                        mapa_full_x = mini_x / self.minimapa.escala
                        mapa_full_y = mini_y / self.minimapa.escala
                        fila_m = int(mapa_full_y // cell_tamano)
                        colun_m = int(mapa_full_x // cell_tamano)
                        self.simula.Clickeo(fila_m, colun_m)

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_c:
                    self.simula.Play()
                    self.fps = 6                                              # MODIFICAR CON DELTA ALGOs
                elif evento.key == pygame.K_x:
                    self.simula.Stop()
                    self.fps = 60                                            # MODIFICAR CON DELTA ALgos
                elif evento.key == pygame.K_s:
                    self.fps -= 8
                elif evento.key == pygame.K_w:
                    self.fps += 8
                elif evento.key == pygame.K_r:
                    self.simula.Crear_Random()
                elif evento.key == pygame.K_q:
                    self.simula.Limpiar_Grid()
                elif evento.key == pygame.K_m:
                    self.mostrar_minimapa = not self.mostrar_minimapa
                elif evento.key == pygame.K_e:
                    self.state_of_tha_chatt.Iniciar_dlg(MSGS)

    def UPDATON(self):                # Toda la logica que se refresca FPS va aqui!
        self.obsrvr.Update_Ubi(self.mapa)
        self.vibR.Pasos()
        self.simula.Update()
        self.mapa.gridd = self.simula.Auto_Mapa()
        self.ray_ca.Emision_Lassers()
        self.state_of_tha_chatt.Updato()

    def DIBUJALO(self):
        #self.pantalla.fill(GRIS)
        self.textuRend.Techo_Piso()
        self.ray_ca.Procesar_Objs(self.sodas)
        self.ray_ca.Render_lasseris(self.pantalla)
        
        self.state_of_tha_chatt.Dibuja_Dialog(self.pantalla)

        if self.mostrar_minimapa:
            self.minimapa.Dibujalow(self.pantalla)
        pygame.display.set_caption(f"JuegoDeLaVida (DOOMiFY) {self.clock.get_fps() :.1f}")
    
    def PAUSALO(self):
        self.DIBUJALO()

        # PAUSA LOOK
        look_overlay = pygame.Surface(RES,pygame.SRCALPHA)
        look_overlay.fill(NEGRO_ALPHA_MED)
        self.pantalla.blit(look_overlay,(0,0))
        pausa_texto = font.render("PAUSA",True,VERDE_VALLE)
        pausa_rect  = pausa_texto.get_rect(center=(RES[0] / 2, RES[1] / 2))
        self.pantalla.blit(pausa_texto,pausa_rect)
        
    def JUGARJUGAR(self):
        global ESTADOS
        while self.jugando:
            self.INTERACCIONES_EVENTUALIS()
            delta = self.clock.tick(self.fps) / 100 
            
            # ESTADOS DEL JUEGO!
            if self.estados_juego == 'EN_VIVO':  
                self.UPDATON()
                self.DIBUJALO()
            elif self.estados_juego == 'PAUSA':
                self.PAUSALO()    
            pygame.display.set_caption(f"JuegoDeLaVida (DOOMiFY) {CLOKR.get_fps() :.1f}")
            pygame.display.update()

        pygame.quit()
        sys.exit()

# COMENZAR!
if __name__ == "__main__":
    Qiuu_ = Gameo()
    Qiuu_.JUGARJUGAR()