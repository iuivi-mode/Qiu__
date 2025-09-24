from VarMamis import *

class Sprite7up:
    def __init__(self,juego,ubi= './Assets/texturas/7UPs/pepsi.png',pos=(10.2,7.3), escala=1.20):
        self.juego = juego
        self.obsr = juego.obsrvr
        self.x,self.y = pos[0] * cell_tamano,pos[1] * cell_tamano
        self.escala = escala
        
        self.imgg = pygame.image.load(ubi).convert_alpha()
        self.imgg_width = self.imgg.get_width()
        self.imgg_mitad_width = self.imgg.get_width() // 2
        self.imgg_radio = self.imgg_width / self.imgg.get_height()
        self.dx,self.dy,self.theta,self.pantalla_x,self.distancia,self.normal_dist = 0,0,0,0,1,1
        self.sprite_mita_wee=0
    def Dame_Proyeccion_Refresco(self):
        proj = PANTALLA_DIST / self.normal_dist * self.escala
        proj_w,proj_h = proj * self.imgg_radio, proj
        
        if proj_w > 0 and proj_h > 0:
            
            imag = pygame.transform.scale(self.imgg,(proj_w,proj_h))
            self.sprite_mita_wee = proj_w // 2
            pos = self.pantalla_x - self.sprite_mita_wee,PANTALLA_MITAD_HIGH - proj_h // 2
            
            return(self.normal_dist,imag,pos) # Data para dibujar sprite
        return None
        
        # self.ggame.raycasting.objectos_pal_render.append((self.normal_dist,imag,pos)) # how can i implement this?
    def Dame_Sprite(self):
        dx = self.x - self.obsr.j_pos_x
        dy = self.y - self.obsr.j_pos_y
        self.dx,self.dy = dx,dy
        self.theta = math.atan2(dy,dx) # distancia de jugador a sprite
        
        deltai = self.theta - self.obsr.angulo_rot
        if(dx > 0 and self.obsr.angulo_rot > math.pi) or (dx < 0 and dy < 0):
            deltai += math.tau
        rayos_delta = deltai / DELTA_ANGUL
        self.pantalla_x = (MEDIO_NUM_RAYS + rayos_delta) * RAY_RES
        
        self.distancia = math.hypot(dx,dy)
        self.normal_dist = self.distancia * math.cos(deltai)

        # if -self.imgg_mitad_width < self.pantalla_x < (RES[0] + self.imgg_mitad_width) and self.normal_dist > 0.5:
        #     self.Dame_Proyeccion_Refresco()
        
    def Updateo(self):
        self.Dame_Sprite()
        if -self.imgg_mitad_width < self.pantalla_x < (RES[0] + self.imgg_mitad_width) and self.normal_dist > 0.5:
            return self.Dame_Proyeccion_Refresco() # hacerlo de nuevo en el update 
        return None