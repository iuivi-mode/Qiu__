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
            if self.grido.celdas[nueva_fila][nueva_colu] > 0:    # este acepta cualquier numero (lo cual ocupamos para renderizar texturas con un ID)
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
        
        if self.Jugando():
            # Timer
            tiempo_actual = pygame.time.get_ticks()
            if tiempo_actual - self.ulti_refresher > self.refresher:
                self.ulti_refresher = tiempo_actual
                
                for fila_updt in range(self.fila_sim):
                    for colu_updt in range(self.colu_sim):
                        vecinos_vivos = self.Cuantos_Vecinos_Vivos(self.grido,fila_updt,colu_updt)      
                        celda_valor = self.grido.celdas[fila_updt][colu_updt]
                        
                        # if celda_valor == 1:
                        if celda_valor > 0:
                            if vecinos_vivos > 3 or vecinos_vivos < 2:
                                self.grido_temporal.celdas[fila_updt][colu_updt] = 0
                            else:
                                #self.grido_temporal.celdas[fila_updt][colu_updt] = 1
                                self.grido_temporal.celdas[fila_updt][colu_updt] = celda_valor
                        else: # reproduccion
                            if vecinos_vivos == 3:
                                # self.grido_temporal.celdas[fila_updt][colu_updt] = 1
                                self.grido_temporal.celdas[fila_updt][colu_updt] = random.randint(1,5)
                            else:
                                self.grido_temporal.celdas[fila_updt][colu_updt] = 0
                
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
            return self.gridd[fila][colu] > 0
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
            return self.gridd[fila][colu]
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
        (30, 20, 30),   
        (150, 254, 56),   
        (254, 150, 56),   
        (56, 150, 254),   
        (254, 56, 150),   
        (200, 200, 200)   
    ]
        celda_scalada = cell_tamano * scala
        for fila in range(len(self.gridd)):
            for colu in range(len(self.gridd[0])):
                cua_x = colu * celda_scalada
                cua_y = fila * celda_scalada
                id_textura = self.gridd[fila][colu]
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

    def Dibujalow(self, pantalla_principal):
        self.mini_superficie_disp.fill(TRANSPARETE_ALV)
        self.mapa.MiniMap(self.mini_superficie_disp, self.escala)
        self.jugador.En_MiniMap(self.mini_superficie_disp, self.escala) # ubicacion jugador y mapa
        
        # Poner mascara el blanco muestra el mapa y el transparente no 
        self.mini_superficie_disp.blit(self.mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        pygame.draw.circle(                                             # dibujar BORDE
            self.mini_superficie_disp,
            BLANCO_ALPHA,
            (self.res[0] / 2, self.res[1] / 2),
            self.res[0] / 2,
            2
        )
        
        pantalla_principal.blit(self.mini_superficie_disp, self.pos)    # RENDER MINIMAPA