from VarMamis import *

class Jugador:
    def __init__(self):
        self.j_pos_x = RES[0] / 2
        self.j_pos_y = RES[1] / 2
        self.j_radio = 12
        
        self.angulo_rot           =  0 # 45 * RADNT
        self.direccion_cambio     =  0
        self.direccion_camino     =  0 # 1 avanza -1 retrocede 0 es statico
        self.velo_movimiento      =  0.9
        self.velo_rota            =  0.8 * RADNT
        
        self.varriba = 0
        self.varriba_velo =5
        
          
    def Update_Ubi(self,mapa):
        keys = pygame.key.get_pressed()
        
        self.direccion_cambio     =  0
        self.direccion_camino     =  0
        
        if keys[pygame.K_RIGHT]:
            self.direccion_cambio =  1
        if keys[pygame.K_LEFT]:
            self.direccion_cambio = -1
        if keys[pygame.K_UP]:
            self.direccion_camino =  1
        if keys[pygame.K_DOWN]:
            self.direccion_camino = -1
        if keys[pygame.K_u]:
            self.varriba += self.varriba_velo
        if keys[pygame.K_j]:
            self.varriba -= self.varriba_velo
        
        self.varriba=max(-250,min(250,self.varriba))
            
        self.angulo_rot          += self.direccion_cambio * self.velo_rota
        # cOllisionixXx       
        direccion_movi            = self.direccion_camino * self.velo_movimiento
        # movimiento vector
        dx = math.cos(self.angulo_rot) * direccion_movi
        dy = math.sin(self.angulo_rot) * direccion_movi
        offset_collision= self.j_radio * (1 if direccion_movi > 0 else -1)

        # guardar pos para collision
        sigg_X                    = self.j_pos_x + dx + math.cos(self.angulo_rot) * offset_collision
        sigg_y                    = self.j_pos_y + dy + math.sin(self.angulo_rot) * offset_collision
        
        # slide fx en pared 
        if not mapa.Pared_(sigg_X,self.j_pos_y):
            self.j_pos_x += dx
        if not mapa.Pared_(self.j_pos_x,sigg_y):
            self.j_pos_y += dy
            
        # if self.angulo_rot < 0:
        #     self.angulo_rot += PI2
        # if self.angulo_rot > PI2:
        #     self.angulo_rot -= PI2
        self.angulo_rot %= PI2
            
        # LOOP EN MAPA
        self.j_pos_x %= RES[0]
        self.j_pos_y %= RES[1]
            

            
        
        
        
    def Render_Juga(self,pantalla):
        
        pygame.draw.circle(pantalla,(255,23,25),(self.j_pos_x,self.j_pos_y),self.j_radio) # obsrvr
        
        pygame.draw.line(pantalla,(250,20,25),(self.j_pos_x,self.j_pos_y),(self.j_pos_x + math.cos(self.angulo_rot) * 60, self.j_pos_y + math.sin(self.angulo_rot) * 60))# Pa donde observa?
        
    def En_MiniMap(self, pantalla, scala):
        scala_x = self.j_pos_x * scala
        scala_y = self.j_pos_y * scala
        
        # tu estas aqui!
        pygame.draw.circle(pantalla,(255,23,0),(scala_x,scala_y),self.j_radio * scala)
        
        # Viendo hacia
        linea_vista = 80 * scala
        pygame.draw.line(pantalla,
                         (255,0,0),
                         (scala_x,scala_y),
                         (scala_x + math.cos(self.angulo_rot) * linea_vista,
                          scala_y + math.sin(self.angulo_rot) * linea_vista))
        
        