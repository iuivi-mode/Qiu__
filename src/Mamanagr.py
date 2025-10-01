"""
    NIVEL = ESTADO en este doc!
    encargado de gestar el cambio de escenarios(texturas, dimensiones)
    generados por la interaccion con el juego 
    Esto sustituye el metodo en el game loop 
    INTERACCIONES_EVENTUALIS
    para hacer dicho metodo solo inicializar estas clases 

    
"""

from VarMamis import *
from _7Upject import SodAnimation , Refreskera_HNDR , Soda_Pop , CollKtablesS

class Init_Manager:
    def __init__(self,juego):
        self.juego = juego
    
    def Eventualis(self,event):
        pass # lo van a sobreescribir las subclases bassadas de esta
    def Updatr(self,delta):
        pass
    def Manage(self,pantalla):
        pass
    
class CEO_:  # metodos para cambiar de nivel o contexto
    def __init__(self,inito_nombre,initobjct_):
        self.niveles = {}
        self.nivel_actual = None
        self.nmbre = inito_nombre
        if initobjct_:
            self.Agrega_Nivel(inito_nombre,initobjct_)
            self.Cambia_Nivel(inito_nombre)
    def Agrega_Nivel(self, nivel_nombre,nivel_objct):
        self.niveles[nivel_nombre] = nivel_objct
        # name = nivel.juego.estados_juego 
        # self.niveles[name] = nivel

    def Cambia_Nivel(self, nivel_nombre):
        if nivel_nombre in self.niveles:
            self.nivel_actual = nivel_nombre
    def Q_Nivel(self):
        print(self.nmbre)

    def Dame_Nivel(self):
        return self.niveles.get(self.nivel_actual)

    def Eventualis(self, event):
        nivel = self.Dame_Nivel()
        if nivel:
            nivel.Eventualis(event)

    def Updatr(self, delta):
        nivel = self.Dame_Nivel()
        if nivel:
            nivel.Updatr(delta)
    
    def Manage(self, pantalla):
        nivel = self.Dame_Nivel()
        if nivel:
            nivel.Manage(pantalla)
            


class Ceo_Play(Init_Manager):
    def Eventualis(self, event):
        self.juego.state_of_tha_chatt.Eventukis(event)
        
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                self.juego.ceo_.Cambia_Nivel('PAUSA')
                self.juego.vibR.Pausa_()
                self.juego.vibR.Pausa_Foreva()
            elif event.key == pygame.K_u:
                self.juego.mostrar_overlay = not self.juego.mostrar_overlay

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_ubi = pygame.mouse.get_pos()
            if self.juego.mostrar_overlay and self.juego.overlay_gui.rect.collidepoint(mouse_ubi):
                self.juego.overlay_gui.handle_click(mouse_ubi)
            elif self.juego.mostrar_minimapa and self.juego.minimapa.rect.collidepoint(mouse_ubi):
                mini_x = mouse_ubi[0] - self.juego.minimapa.pos[0]
                mini_y = mouse_ubi[1] - self.juego.minimapa.pos[1]
                mapa_full_x = mini_x / self.juego.minimapa.escala
                mapa_full_y = mini_y / self.juego.minimapa.escala
                fila_m = int(mapa_full_y // cell_tamano)
                colun_m = int(mapa_full_x // cell_tamano)
                self.juego.simula.Clickeo(fila_m, colun_m)
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                self.juego.simula.Play() 
            elif event.key == pygame.K_x:
                self.juego.simula.Stop() 
            elif event.key == pygame.K_s:
                self.juego.simula.refresher += 20 
            elif event.key == pygame.K_w:
                self.juego.simula.refresher = max(0, self.juego.simula.refresher - 20) 
            elif event.key == pygame.K_r:
                self.juego.simula.Stop()
                self.juego.simula.Crear_Random()
            elif event.key == pygame.K_q:
                self.juego.simula.Stop()
                self.juego.simula.Limpiar_Grid()
            elif event.key == pygame.K_m:
                self.juego.mostrar_minimapa = not self.juego.mostrar_minimapa
            elif event.key == pygame.K_v:
                self.juego.overlay_simulation.Play() 
            elif event.key == pygame.K_b:
                self.juego.overlay_simulation.Stop() 
            elif event.key == pygame.K_g:
                print("shifteando sprites.")
                self.juego.overlay_gui.data.Inicio_Rando()
                self.juego.overlay_gui.dirty = True 
            elif event.key == pygame.K_PERIOD: 
                self.juego.overlay_gui.data.Limpiar()
                self.juego.overlay_gui.dirty = True 
            elif event.key == pygame.K_e:
                contactO_sprite = False
                for sprite in self.juego.refreskera.lista_refreskera: 
                    if isinstance(sprite, Soda_Pop) and sprite.visible and sprite.estan_cercA_:
                        self.juego.dialogo_kawaii.Iniciar_dlg(sprite.info_messages)
                        contactO_sprite = True
                        break
                if not contactO_sprite:
                    if self.juego.dialogo_kawaii.activo_:
                        self.juego.dialogo_kawaii.Cerrandy()
                    else:
                        self.juego.dialogo_kawaii.Iniciar_dlg(MSGS)


    def Updatr(self, delta):
        self.juego.UPDATON(delta)

    def Manage(self, pantalla):
        self.juego.DIBUJALO()

class Pausa__(Init_Manager):
    def Eventualis(self, event):
        if event.type == pygame.KEYUP and event.key == pygame.K_ESCAPE:
            self.juego.ceo_.Cambia_Nivel('EN_VIVO')
            self.juego.vibR.Foreva()

    def Manage(self, pantalla):
        self.juego.DIBUJALO()
        look_overlay = pygame.Surface(RES, pygame.SRCALPHA)
        look_overlay.fill(PAUSA_NARA_ALPHA_MED)
        pantalla.blit(look_overlay, (0, 0))
        pausa_texto = font.render("PAUSA", True, VERDE_VALLE)
        pausa_rect = pausa_texto.get_rect(center=RES_MITADES)
        pantalla.blit(pausa_texto, pausa_rect)

class Lobby_(Init_Manager):
    def Eventualis(self, event):
        accion = self.juego.lobby_menu.Accione(event)
        if accion == "COMENZAR":
            self.juego.ceo_.Cambia_Nivel('EN_VIVO')
            self.juego.vibR.Foreva()

    def Manage(self, pantalla):
        self.juego.DIBUJALO()
        fondo_ovrlay = pygame.Surface(RES, pygame.SRCALPHA)
        fondo_ovrlay.fill(NEGRO_ALPHA_MED)
        pantalla.blit(fondo_ovrlay, (0, 0))
        self.juego.lobby_menu.Render_Butts(pantalla)