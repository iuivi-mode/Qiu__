#from VarMamis import *
from Buttoneria import ButtText,UI_BUTTS,ButtIMG
from Dialogogia import Dial_Basic0,Dial_Kawaii
from ConwayMapYMiniMap import Simulatio , Mapaa, MiniMapa_GUI, OverlayGrido ,Overlay_GUI,OverlaySimulatio
from Jogador import Jugador
from Renderizadr import Renderer
from Ambiance import SoundVibR
from Mamanagr import *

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
        
        self.estados_juego = ['LOBBY','EN_VIVO','PAUSA']
        self.jugando_ahora =Ceo_Play(self)
        self.pausado       =Pausa__(self)
        self.en_el_lobby_  = Lobby_(self)

        self.ceo_ = CEO_(self.estados_juego[0],self.en_el_lobby_)
        self.ceo_.Agrega_Nivel(self.estados_juego[1],self.jugando_ahora)
        self.ceo_.Agrega_Nivel(self.estados_juego[2],self.pausado)
        info_objetos_xd = ["This is an ancient relic.", "It seems to hum with a strange energy...", "Maybe it's just a trash can."]

        self.maxi_high = 2.2

    def Generar_Sprites_Desde_Overlay(self):
        print("repartiendo refresc0s...")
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
                    self.refreskera.Dame_SpritE(Soda_Pop(self, ubi='./Assets/texturas/7UPs/trash.png',
                                                         pos=pos, info_messages=info,
                                                         escala=2.3, shifteo=0.2,
                                                         colisionO_= DISTANCIA_POP
                                                         ))
                elif symbol == "x":
                    self.refreskera.Dame_SpritE(SodAnimation(self, ubi='./Assets/texturas/7UPs/animados/prueba/0.png', pos=pos, escala=2.2)) 

    def Mundo_Altura(self):
 
        maxi_high = 5.2  #

        for fila in self.mapa.gridd:
            for cell_data in fila:
                # cell_data is our tuple: (texture_id, high_scala, floor_gap_scale)
                high_scala = cell_data[1]
                if high_scala > maxi_high:
                    maxi_high = high_scala

        self.maxi_high = maxi_high
            
    def INTERACCIONES_EVENTUALIS(self):
        for evento in pygame.event.get():
            if evento.type == pygame.MOUSEBUTTONDOWN: 
                print(f"\nESTADO-NIVEL: {self.ceo_.Q_Nivel()}")

            if evento.type == pygame.QUIT:
                self.jugando = False
            self.ceo_.Eventualis(evento)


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
        
        self.Mundo_Altura()
        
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


    def JUGARJUGAR(self):
        while self.jugando:
            delta = self.clock.tick(self.fps) / 1000.0 
            self.INTERACCIONES_EVENTUALIS()
            self.ceo_.Updatr(delta)
            self.ceo_.Manage(self.pantalla)
           
            pygame.display.update()
            
            # if self.estados_juego == 'EN_VIVO':  
            #     self.UPDATON(delta)
            #     self.DIBUJALO()
            # elif self.estados_juego == 'PAUSA':
            #     self.PAUSALO()    
            # elif self.estados_juego == 'LOBBY':
            #     self.LOBBY_()
        
        pygame.quit()
        sys.exit()

# COMENZAR!
if __name__ == "__main__":
    Qiuu_ = Gameo()
    Qiuu_.JUGARJUGAR()