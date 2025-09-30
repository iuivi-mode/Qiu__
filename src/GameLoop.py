from VarMamis import *
from Buttoneria import ButtText,UI_BUTTS,ButtIMG
from Dialogogia import Dial_Basic0,Dial_Kawaii
from ConwayMapYMiniMap import Simulatio , Mapaa, MiniMapa_GUI, OverlayGrido ,Overlay_GUI,OverlaySimulatio
from Jogador import Jugador
from Renderizadr import Renderer
from Ambiance import SoundVibR
from _7Upject import SodAnimation , Refreskera_HNDR , Soda_Pop , CollKtablesS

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
        self.renderor = Renderer(self)
        self.vibR = SoundVibR(self)
        self.vibR.Foreva()
        
        self.dialogo_kawaii = Dial_Kawaii(ubi_f_kawaii='./Assets/texturas/kawais/emplo.png')
        self.state_of_tha_chatt = self.dialogo_kawaii      
                                
        self.mostrar_minimapa = True
        self.minimapa = MiniMapa_GUI(self.mapa, self.obsrvr, 'BoRi', padding=40)
        self.refreskera = Refreskera_HNDR(self)
        overlay_cell_tamano = 50
        self.mostrar_overlay = False
        OV_FILAS=24
        OV_COLS = 24
        OV_CELL_TAM = 16
        
        overlay_data = OverlayGrido(self,OV_FILAS, OV_COLS)
        self.overlay_gui = Overlay_GUI(self,overlay_data, self.minimapa)
        self.mostrar_overlay = False
        
        self.overlay_simulation = OverlaySimulatio(overlay_data)
        
        self.lobby_menu = UI_BUTTS()
        ir_botton = ButtText(self,PANTALLA_MITAD_WEED,350,200,50," IR ",font,accion="COMENZAR")
        confo_botton = ButtText(self,PANTALLA_MITAD_WEED,150,200,50," ??? ",font,accion="COMENZAR")
        self.lobby_menu.Agrega_Butts(ir_botton)
        self.lobby_menu.Agrega_Butts(confo_botton)
        
        self.estados_juego = 'EN_VIVO'
        
        # self.refreskera = Refreskera_HNDR(self)
        # self.refreskera.Dame_SpritE(SodAnimation(self, pos=(10, 3.0), escala=2.2, ubi='./Assets/texturas/7UPs/animados/prueba/0.png'))
        # self.refreskera.Dame_SpritE(CollKtablesS(self, pos=(7, 2), ubi='./Assets/texturas/7UPs/soda.png',escala=0.8,colisionO_= DISTANCIA_COLLKTABLE))
        # self.refreskera.Dame_SpritE(Soda_Pop(self, pos=(3, 12), ubi='./Assets/texturas/7UPs/trash.png', info_messages=info_message_list,escala=2.3,shifteo=0.2))
        info_message_list = ["This is an ancient relic.", "It seems to hum with a strange energy...", "Maybe it's just a trash can."]


    def Generar_Sprites_Desde_Overlay(self):
        print("Generating sprites from overlay grid...")

        self.refreskera.lista_refreskera.clear()
        grid_data = self.overlay_gui.data
        
        for r, row_data in enumerate(grid_data.celdas):
            for c, symbol in enumerate(row_data):
                # iniciarlo al centro ( opcional )
                pos = (c + 0.5, r + 0.5)
                
                if symbol == "o":
                    self.refreskera.Dame_SpritE(CollKtablesS(self, ubi='./Assets/texturas/7UPs/soda.png', pos=pos, escala=0.8))
                elif symbol == "^":
                    info = ["An object placed from the editor.", "It seems important."]
                    self.refreskera.Dame_SpritE(Soda_Pop(self, ubi='./Assets/texturas/7UPs/trash.png', pos=pos, info_messages=info, escala=2.3, shifteo=0.2))
                elif symbol == "x":
                    self.refreskera.Dame_SpritE(SodAnimation(self, ubi='./Assets/texturas/7UPs/animados/prueba/0.png', pos=pos, escala=2.2)) 
                    
    def INTERACCIONES_EVENTUALIS(self):
        for evento in pygame.event.get():
            if evento.type == pygame.MOUSEBUTTONDOWN:
                print(f"\nGame State is currently: {self.estados_juego}")

            if evento.type == pygame.QUIT:
                self.jugando = False
            
            self.state_of_tha_chatt.Eventukis(evento)
            
            if evento.type == pygame.KEYUP:
                if evento.key == pygame.K_ESCAPE:
                    if self.estados_juego == 'EN_VIVO':
                        self.estados_juego = 'PAUSA'
                        self.vibR.Pausa_()
                        self.vibR.Pausa_Foreva()
                    elif self.estados_juego == 'PAUSA':
                        self.estados_juego = 'EN_VIVO'
                        self.vibR.Foreva()
                elif evento.key == pygame.K_z:
                    if self.estados_juego == 'LOBBY':
                        self.estados_juego = "EN_VIVO"
                    elif self.estados_juego == 'EN_VIVO':
                        self.estados_juego = 'LOBBY'
                        self.vibR.Pausa_Foreva()
                elif evento.key == pygame.K_u:
                    self.mostrar_overlay = not self.mostrar_overlay
            
            if self.estados_juego == 'EN_VIVO':
                if evento.type == pygame.MOUSEBUTTONDOWN:
                    mouse_ubi = pygame.mouse.get_pos()
                    print(f"--- MOUSE CLICK UBI {mouse_ubi} ---")

                    overlay_activo_ = self.mostrar_overlay
                    overlay_hovereado = self.overlay_gui.rect.collidepoint(mouse_ubi)
                    # print(f"Overlay: esta corriedno? {overlay_activo_}, clickeo o hovereo? {overlay_hovereado}")

                    if overlay_activo_ and overlay_hovereado:
                        self.overlay_gui.handle_click(mouse_ubi)
                    
                    # logica minimap
                    minimap_activo_ = self.mostrar_minimapa
                    minimap_clickeado = self.minimapa.rect.collidepoint(mouse_ubi)
                    
                    if not overlay_activo_ and minimap_activo_ and minimap_clickeado:
                        print(">>> ACTION: Handling MINIMAP click.")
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
                    elif evento.key == pygame.K_x:
                        self.simula.Stop()
                    elif evento.key == pygame.K_s:
                        self.simula.refresher +=20
                    elif evento.key == pygame.K_w:
                        self.simula.refresher = max(0,self.simula.refresher - 20)
                    elif evento.key == pygame.K_r:
                        self.simula.Stop()
                        self.simula.Crear_Random()
                    elif evento.key == pygame.K_q:
                        self.simula.Stop()
                        self.simula.Limpiar_Grid()
                    elif evento.key == pygame.K_m:
                        self.mostrar_minimapa = not self.mostrar_minimapa
                    elif evento.key == pygame.K_v:
                        self.overlay_simulation.Play()
                    elif evento.key == pygame.K_b:
                        self.overlay_simulation.Stop()
                    elif evento.key == pygame.K_g:
                        print("Randomizing overlay grid and sprites.")
                        self.overlay_gui.data.Inicio_Rando()
                        self.overlay_gui.dirty = True 
                    
                    elif evento.key == pygame.K_PERIOD: 
                        self.overlay_gui.data.Limpiar()
                        self.overlay_gui.dirty = True 
                    elif evento.key == pygame.K_e:
                        contactO_sprite = False
                        for sprite in self.refreskera.lista_refreskera:
                            if isinstance(sprite, Soda_Pop) and sprite.visible and sprite.estan_cercA_:
                                self.dialogo_kawaii.Iniciar_dlg(sprite.info_messages)
                                contactO_sprite = True
                                break
                        if not contactO_sprite:
                            if self.dialogo_kawaii.activo_:
                                self.dialogo_kawaii.Cerrandy()
                            else:
                                self.dialogo_kawaii.Iniciar_dlg(MSGS)
                        
            if self.estados_juego == 'LOBBY':
                accion = self.lobby_menu.Accione(evento)
                if accion == "COMENZAR":
                    self.estados_juego = "EN_VIVO"
                    self.vibR.Foreva()
                elif accion == "info":
                    print("xdxdxd")

    def UPDATON(self,delta):
        
        self.vibR.Pasos()
        self.simula.Update()
        self.overlay_simulation.Update()
        
        if self.overlay_simulation.jugando:
            # self.overlay_simulation.Update()
            self.Generar_Sprites_Desde_Overlay()
            self.overlay_gui.dirty = True
            
        self.refreskera.update(delta)
        self.mapa.gridd = self.simula.Auto_Mapa()
        self.obsrvr.Update_Ubi(self.mapa,delta)
        self.state_of_tha_chatt.Updato()

    def DIBUJALO(self):
        self.renderor.render()
        self.dialogo_kawaii.Dibuja_Dialog(self.pantalla)
        self.state_of_tha_chatt.Dibuja_Dialog(self.pantalla)

        if self.mostrar_minimapa:
            self.minimapa.Dibujalow(self.pantalla)
                # si lo activaste ahora sobrepon el mapa
        if self.mostrar_overlay:
            self.overlay_gui.Dibujalow(self.pantalla)
            
            
        pygame.display.set_caption(f"JuegoDeLaVida (DOOMiFY) {self.clock.get_fps() :.1f}")
    
    def PAUSALO(self):
        self.DIBUJALO()
        look_overlay = pygame.Surface(RES,pygame.SRCALPHA)
        look_overlay.fill(PAUSA_NARA_ALPHA_MED)
        self.pantalla.blit(look_overlay,(0,0))
        pausa_texto = font.render("PAUSA",True,VERDE_VALLE)
        pausa_rect  = pausa_texto.get_rect(center=RES_MITADES)
        self.pantalla.blit(pausa_texto,pausa_rect)
        
    def LOBBY_(self):
        fondo_ovrlay = pygame.Surface(RES,pygame.SRCALPHA)
        fondo_ovrlay.fill(NEGRO_ALPHA_MED)
        self.pantalla.blit(fondo_ovrlay,(0,0))    
        self.lobby_menu.Render_Butts(self.pantalla)

    def JUGARJUGAR(self):
        while self.jugando:
            self.INTERACCIONES_EVENTUALIS()
            delta = self.clock.tick(self.fps) / 1000.0 
            
            if self.estados_juego == 'EN_VIVO':  
                self.UPDATON(delta)
                self.DIBUJALO()
            elif self.estados_juego == 'PAUSA':
                self.PAUSALO()    
            elif self.estados_juego == 'LOBBY':
                self.LOBBY_()
                
            pygame.display.update()

        pygame.quit()
        sys.exit()

# COMENZAR!
if __name__ == "__main__":
    Qiuu_ = Gameo()
    Qiuu_.JUGARJUGAR()