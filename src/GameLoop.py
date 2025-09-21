# from Buttoneria import *
# from Grido import Grido
from Dialogogia import *
from ConwaySimulacra import Simulatio , Mapaa
from Jogador import Jugador
from RayCastrr import RayCastaman\
    

# Inicia objetos
simula             = Simulatio(RES,cell_tamano) # el mundo
mapa_mundi         = simula.Auto_Mapa()
mapa               = Mapaa(mapa_mundi)
obsrvr             = Jugador()                  # el observador(jugador)
ray_ca             = RayCastaman(obsrvr,mapa)
state_of_tha_chatt = Dialog_Swipell()           # el mundo interactua contigo
minimap_scala      = 0.25
minimap_res        = (RES[0] * minimap_scala, RES[1] * minimap_scala)
minimap_pos        = (RES[0] - minimap_res[0] - 10,10)
mostrar_minimapa   = True                       # Minimapa 2D (GoL_Land)

def Eventualia():
    global FPS,mostrar_minimapa
    # eventos son acciones del usuario al juego...
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:   
            jugando_= False
            pygame.quit()
            sys.exit()
            
        if evento.type == pygame.MOUSEBUTTONDOWN:
            mouse_ubi = pygame.mouse.get_pos()
            fila_m = mouse_ubi[1] // cell_tamano
            colun_m = mouse_ubi[0] // cell_tamano
            simula.Clickeo(fila_m,colun_m)
           
        #insertar dialogo
        state_of_tha_chatt.Eventukis(evento) 
        
        if evento.type == pygame.KEYDOWN: # KEYDOWN es el trigger madre del teclado
            if evento.key == pygame.K_RETURN:
                simula.Play()
                
            elif evento.key == pygame.K_SPACE:
                simula.Stop()
                    
            elif evento.key == pygame.K_w:
                FPS += 2
                
            elif evento.key == pygame.K_s:
                if FPS > 5:
                    FPS -= 2
                    
            elif evento.key == pygame.K_r:
                simula.Crear_Random()
                
            elif evento.key == pygame.K_q:
                simula.Limpiar_Grid()
                
            elif evento.key == pygame.K_m:
                mostrar_minimapa = not mostrar_minimapa
            elif evento.key == pygame.K_e:
                state_of_tha_chatt.Iniciar_dlg(MSGS)
                  
while jugando_: 
            
    Eventualia()   
    obsrvr.Update_Ubi()                # UFGADOR  
    #simula.Dibuja_Simu(PANTALLA)
    simula.Update()
    mapa.gridd = simula.Auto_Mapa()    # Actualizar mapoide
    PANTALLA.fill(GRIS)
    ray_ca.Emision_Lassers()           # lanzamos lasser de vista 
    ray_ca.Render_lasseris(PANTALLA) 
    
    state_of_tha_chatt.Updato()        # actualizar mensajes obviously xd
    
    # Minimap Superficie (ACTIVALO CON TECLA m)
    mini_superficie = pygame.Surface(minimap_res)  
    mapa.MiniMap(mini_superficie,minimap_scala)
    obsrvr.En_MiniMap(mini_superficie,minimap_scala)    # insertar jugador(obsrvr)...
    pygame.draw.rect(mini_superficie,(25,255,155),mini_superficie.get_rect(),2)    # Border minimapa
   
    # Mostrar Mapa??
    if mostrar_minimapa:
        PANTALLA.blit(mini_superficie,minimap_pos)
    state_of_tha_chatt.Dibuja_Dialog(PANTALLA)
    #obsrvr.Render_Juga(PANTALLA)
    #mapa.Render_Mapa(PANTALLA)
    pygame.display.set_caption(f"JuegoDeLaVida (DOOMiFY) {CLOKR.get_fps() :.1f}")
    pygame.display.update()
    delta= CLOKR.tick(FPS) / 100 # pantalla refresh y frame rate por asi decirlo
     
