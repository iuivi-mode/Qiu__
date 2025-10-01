from Grido import *

class Simulatio:
    
    def __init__(self,resol,celda_tamanio):
        self.grido = Grido(resol,celda_tamanio)
        self.grido_temporal = Grido(resol,celda_tamanio)
        self.fila_sim = resol[0] // celda_tamanio
        self.colu_sim = resol[1] // celda_tamanio
        # añadir inicio random
        self.grido.Inicio_Rando()
        # interaccion
        self.jugando = False
        
        # Timer Delta
        self.refresher = 200
        self.ulti_refresher = 0
        
    def Dibuja_Simu(self,pantalla):
        self.grido.Dibujalo(pantalla)
    
    def Cuantos_Vecinos_Vivos(self,grid,filaZ ,coluZ):
        vecinos_vivos = 0
        vecinos = [(-1,-1),
                   (-1, 0),
                   (-1, 1),
                   ( 0,-1),
                   ( 0, 1),
                   ( 1,-1),
                   ( 1, 0),
                   ( 1, 1)]
        for veci_alado in vecinos:
            nueva_fila = (filaZ + veci_alado[0]) % self.fila_sim
            nueva_colu = (coluZ + veci_alado[1]) % self.colu_sim
            # if self.grido.celdas[nueva_fila][nueva_colu] == 1: # este es el clasico para reconocer valores binarios
            if self.grido.celdas[nueva_fila][nueva_colu][0] > 0:    # este acepta cualquier numero (lo cual ocupamos para renderizar texturas con un ID)
                vecinos_vivos += 1
        return vecinos_vivos
    
    def Cuantas_Filas_Col(self):
      # print(f"cols --> {self.colu_sim} filas --> {self.fila_sim}")
        total_filas_cols = (self.fila_sim,self.colu_sim)
        return total_filas_cols
                              
    def Grid_Mimetics(self,grid1,grid2):
    # copiar arreglo temporal al grido original
        for fila_OG in range(self.fila_sim):
            for colu_OG in range(self.colu_sim):
                grid1[fila_OG][colu_OG] = grid2[fila_OG][colu_OG]  
        
    def Update(self):
        
        if self.jugando:
            # Timer
            tiempo_actual = pygame.time.get_ticks()
            if tiempo_actual - self.ulti_refresher > self.refresher:
                self.ulti_refresher = tiempo_actual
                
                for fila_updt in range(self.fila_sim):
                    for colu_updt in range(self.colu_sim):
                        vecinos_vivos = self.Cuantos_Vecinos_Vivos(self.grido,fila_updt,colu_updt)      
                        celda_tup   =  self.grido.celdas[fila_updt][colu_updt]
                        celda_valor = celda_tup[0]
                        
                        # if celda_valor == 1:
                        if celda_valor > 0:
                            if vecinos_vivos > 3 or vecinos_vivos < 2:
                                self.grido_temporal.celdas[fila_updt][colu_updt] = (0,0,0)
                            else:
                                #self.grido_temporal.celdas[fila_updt][colu_updt] = 1
                                self.grido_temporal.celdas[fila_updt][colu_updt] = celda_tup
                        else: # reproduccion
                            if vecinos_vivos == 3:
                                # self.grido_temporal.celdas[fila_updt][colu_updt] = 1
                                textura_nuev = random.randint(1, 5)
                                high__ = random.uniform(0.4, 5.2) # Give newborn walls a random height
                                self.grido_temporal.celdas[fila_updt][colu_updt] = (textura_nuev, high__, 0.0)
                        
                            else:
                                self.grido_temporal.celdas[fila_updt][colu_updt] = (0,0,0)
                
                self.Grid_Mimetics(self.grido.celdas,self.grido_temporal.celdas)
                
    def Auto_Mapa(self):
        return self.grido.celdas
            
    def Jugando(self):
        return self.jugando
    
    def Play(self):
        play = self.jugando = True
        return  play 
    
    def Stop(self):
        para =  self.jugando = False
        print(f"ultimo arreglo celdas --> {self.Auto_Mapa()}")
        return para
    
    def Limpiar_Grid(self):
      # if self.Jugando() == False:
        self.grido.Limpiar()
    
    def Crear_Random(self):
      # if self.Jugando() == False:
        self.grido.Inicio_Rando()
        print(f" celdas random --> {self.grido.celdas}")   
         
    def Clickeo(self,fils,cols):
      #  if self.Jugando() == False:
        self.grido.Click(fils,cols) 

class Mapaa:

    def __init__(self,gridO):
        self.gridd = gridO

    # checa collision en px
    def Pared_(self,x,y):
        num_filas = (len(self.gridd))    
        if num_filas == 0:
            return 1
        num_colu = len(self.gridd[0])
        if num_colu == 0:
            return 1
        
        # convertir pixeles a grids
        fila = int(y // cell_tamano)
        colu = int(x // cell_tamano)
        
        if 0 <= fila < len(self.gridd) and 0 <= colu < len(self.gridd[0]):
            return self.gridd[fila][colu][0] > 0
        # return True
        else:
            return False

        # valores generados hacerlos que permanezcan en el rango chido
        # if 0 <= fila < num_filas and 0 <= colu < num_colu:
        #     return self.gridd[fila][colu]
        # else:
        #     # si se salen cortanle
        #     return 1
        # return self.gridd[int(y // cell_tamano)][int(x // cell_tamano)] # MALO! hace que se salga del rango
   
    # TEXTURA SELECTA
    def Dame_Textura_ID(self,x,y):
        fila = int(y // cell_tamano)
        colu = int(x // cell_tamano)
        if 0 <= fila < len(self.gridd) and 0 <= colu < len(self.gridd[0]):
            return self.gridd[fila][colu][0]
        # return 1
        else:
            return 0
    
    def Render_Mapa(self,pantalla):
        for fila in range(len(self.gridd)):
            for colu in range(len(self.gridd[0])):
                cua_x = colu * cell_tamano
                cua_y = fila * cell_tamano
                
                if self.gridd[fila][colu]  == 0:
                    pygame.draw.rect(pantalla,(34,37,40),(cua_x,cua_y,cell_tamano - 1, cell_tamano - 1))
                elif self.gridd[fila][colu] == 1:
                    pygame.draw.rect(pantalla,(179,240,34),(cua_x,cua_y,cell_tamano - 1, cell_tamano - 1))
                    
    def MiniMap(self,pantalla,scala):
        colores_textura = [
        APAGADO,   
        VERDE_FOS,   
        CALABAZA,   
        AZUL_BONI,   
        VINO,   
        BLANCO_APAGADO   
    ]
        celda_scalada = cell_tamano * scala
        for fila in range(len(self.gridd)):
            for colu in range(len(self.gridd[0])):
                cua_x = colu * celda_scalada
                cua_y = fila * celda_scalada
                id_textura = self.gridd[fila][colu][0]
                # color minimapa
                color = colores_textura[id_textura] # (150,254,56) if self.gridd[fila][colu] == 1 else (30,20,30)
                pygame.draw.rect(pantalla,color,(cua_x,cua_y,celda_scalada,celda_scalada))
                
class MiniMapa_GUI:
    def __init__(self, mapa, jugador,posicion = 'ToRi', escala=0.25, padding=10):
        self.mapa = mapa
        self.jugador = jugador

        self.escala = escala
        self.res = (RES[0] * self.escala, RES[1] * self.escala)
        pos_x = 0
        pos_y = 0
        
        if posicion == 'ToRi':
            pos_x = RES[0] - self.res[0] - padding
            pos_y = padding
        elif posicion == 'ToLe':
            pos_x = padding
            pos_y = padding
        elif posicion == 'BoRi':
            pos_x = RES[0] - self.res[0] - padding
            pos_y = RES[1] - self.res[1] - padding
        elif posicion == 'BoLe':
            pos_x = padding
            pos_y = RES[1] - self.res[1] - padding    
        
        self.pos = (pos_x,pos_y)
        self.rect = pygame.Rect(self.pos, self.res)  
        self.mini_superficie_disp = pygame.Surface(self.res, pygame.SRCALPHA)
        self.mask = self.Circu_Mask()

    def Circu_Mask(self):
        mask = pygame.Surface(self.res, pygame.SRCALPHA)
        pygame.draw.circle(
            mask,
            BLANCO_ALPHA,
            (self.res[0] / 2, self.res[1] / 2),
            self.res[0] / 2
        )
        return mask

    def Dibujalow(self, pantalla_principal,ovrlay=None,aver_ovrlay=False):
        self.mini_superficie_disp.fill(TRANSPARETE_ALV)
        self.mapa.MiniMap(self.mini_superficie_disp, self.escala)
       

        # if aver_ovrlay and ovrlay:
        #     ovrlay.Dibujalow(self.mini_superficie_disp, self.escala, font) # We need the font
        
        # Poner mascara el blanco muestra el mapa y el transparente no 
        self.mini_superficie_disp.blit(self.mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        pygame.draw.circle(                                             # dibujar BORDE
            self.mini_superficie_disp,
            BLANCO_ALPHA,
            (self.res[0] / 2, self.res[1] / 2),
            self.res[0] / 2,
            2
        )
        
        self.jugador.En_MiniMap(self.mini_superficie_disp, self.escala) # ubicacion jugador y mapa
        
        pantalla_principal.blit(self.mini_superficie_disp, self.pos)    # RENDER MINIMAPA
        
class Overlay_GUI:
    def __init__(self, juego, overlay_data, minimap_gui, scale_factor=1.1):
        self.juego = juego
        self.data = overlay_data
        
        self.res = (int(minimap_gui.res[0] * scale_factor),
                    int(minimap_gui.res[1] * scale_factor))
        self.pos = (minimap_gui.rect.centerx - self.res[0] // 2,
                    minimap_gui.rect.centery - self.res[1] // 2)
        
        self.cell_tamano = self.res[0] / self.data.columnas
        self.rect = pygame.Rect(self.pos, self.res)
        self.bg_surface = pygame.Surface(self.res, pygame.SRCALPHA)
        #pa los simbolitos
        self.symbol_surface = pygame.Surface(self.res, pygame.SRCALPHA)
        
        self.dirty = True  
        self.render_fondoik() 

    def render_fondoik(self):
        self.bg_surface.fill((25, 255, 80, 40))
        for r in range(self.data.filas):
            for c in range(self.data.columnas):
                rect = pygame.Rect(c * self.cell_tamano, r * self.cell_tamano, self.cell_tamano, self.cell_tamano)
                pygame.draw.rect(self.bg_surface, (25, 255, 80, 40), rect, 1)

    def _redraw_symbols(self):

        self.symbol_surface.fill((0, 0, 0, 0)) # limpiar simbolos
        self.data.Dibujalo(self.symbol_surface, font, self.cell_tamano)
        self.dirty = False

    def handle_click(self, screen_pos):
        if self.rect.collidepoint(screen_pos):
            local_x = screen_pos[0] - self.rect.x
            local_y = screen_pos[1] - self.rect.y
            grid_col = int(local_x // self.cell_tamano)
            grid_row = int(local_y // self.cell_tamano)
            self.data.Click(grid_row, grid_col, self.juego.refreskera)
            self.dirty = True # cambiaron los simbols

    def Dibujalow(self, pantalla_principal):

        if self.dirty:
            self._redraw_symbols()

        pantalla_principal.blit(self.bg_surface, self.pos)
        pantalla_principal.blit(self.symbol_surface, self.pos)

class OverlaySimulatio:
    def __init__(self, overlay_grido):
        self.grido = overlay_grido
        self.fila_sim = self.grido.filas
        self.colu_sim = self.grido.columnas
        self.grido_temporal = [["" for _ in range(self.colu_sim)] for _ in range(self.fila_sim)]
        
        self.jugando = False
        self.refresher = 200
        self.ulti_refresher = 0
        
    def Cuantos_Vecinos_Vivos(self, filaZ, coluZ):
        vecinos_vivos = 0
        vecinos = [(-1,-1), (-1, 0), (-1, 1), ( 0,-1), ( 0, 1), ( 1,-1), ( 1, 0), ( 1, 1)]
        for veci_alado in vecinos:
            nueva_fila = (filaZ + veci_alado[0]) % self.fila_sim
            nueva_colu = (coluZ + veci_alado[1]) % self.colu_sim
            if self.grido.celdas[nueva_fila][nueva_colu] != "":
                vecinos_vivos += 1
        return vecinos_vivos
        
    def Update(self):
        if self.jugando:
            tiempo_actual = pygame.time.get_ticks()
            if tiempo_actual - self.ulti_refresher > self.refresher:
                self.ulti_refresher = tiempo_actual
                
                for fila_updt in range(self.fila_sim):
                    for colu_updt in range(self.colu_sim):
                        vecinos_vivos = self.Cuantos_Vecinos_Vivos(fila_updt, colu_updt)      
                        celda_valor = self.grido.celdas[fila_updt][colu_updt]
                        
                        if celda_valor != "": 
                            if vecinos_vivos > 3 or vecinos_vivos < 2:
                                self.grido_temporal[fila_updt][colu_updt] = "" 
                            else:
                                self.grido_temporal[fila_updt][colu_updt] = celda_valor 
                        else: 
                            if vecinos_vivos == 3:
                     
                                self.grido_temporal[fila_updt][colu_updt] = random.choice(["x", "o", "△"])
                            else:
                                self.grido_temporal[fila_updt][colu_updt] = ""

                self.grido.celdas = [row[:] for row in self.grido_temporal]
                
    def Play(self):
        self.jugando = True
    
    def Stop(self):
        self.jugando = False
        
    def Limpiar(self):
        self.celdas = [["" for _ in range(self.columnas)] for _ in range(self.filas)]
        self.juego.refreskera.lista_refreskera.clear()
        
    def Inicio_Rando(self):
        for f in range(self.filas):
          for c in range(self.columnas):
              self.celdas[f][c] = random.choice(["","","","",random.choice(["x","o","△"])])
        self.juego.Generar_Sprites_Desde_Overlay()
