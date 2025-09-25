from VarMamis import *
import os 
from collections import deque

class Sprite7up:
    def __init__(self,juego,ubi= './Assets/texturas/7UPs/pepsi.png',pos=(0,0), escala=1.20,shifteo=0.15):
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
            pos = self.pantalla_x - self.sprite_mita_wee,PANTALLA_MITAD_HIGH - proj_h // 2 + self.obsr.varriba
            
            return(self.normal_dist,imag,pos) # Data para dibujar sprite
        return None
        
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
        
    def Updateo(self):
        self.Dame_Sprite()
        if -self.imgg_mitad_width < self.pantalla_x < (RES[0] + self.imgg_mitad_width) and self.normal_dist > 0.5:
            return self.Dame_Proyeccion_Refresco() # hacerlo de nuevo en el update 
        return None
    
class SodAnimation(Sprite7up):
    def __init__(self, juego, ubi='./Assets/texturas/7UPs/animados/prueba/0.png', pos=(10.2, 7.3), escala=1.2,shifteo=0.15,anim_tiempo=120):
        super().__init__(juego, ubi, pos, escala,shifteo)
        self.anima_time = anim_tiempo
        self.ubi = ubi.rsplit('/',1)[0]
        self.anim_frames = self.Dame_IMGs(self.ubi)
        self.anim_time_prev = pygame.time.get_ticks()
        self.anim_trigg    = False
    
    def Updateo(self):
        render_dat=super().Updateo()
        self.Anime_Time_Check()
        self.Animalo(self.anim_frames)
        return render_dat
        
        
    def Animalo(self,imgs):
        if self.anim_trigg:
            imgs.rotate(-1)
            self.imgg = imgs[0]
        
    
    def Anime_Time_Check(self):
        self.anim_trigg = False
        time_NOW = pygame.time.get_ticks() 
        if time_NOW - self.anim_time_prev > self.anima_time: # Esta wea es clasica pa animar a intervalos 
            self.anim_time_prev = time_NOW
            self.anim_trigg = True
        
    def Dame_IMGs(self,ubi):
        imagss = deque()
        sorte= sorted(os.listdir(ubi),key=lambda x:int(x.split('.')[0]))

        for seq_img_nomb in sorte:
            ubix= os.path.join(ubi,seq_img_nomb)
            if os.path.isfile(ubix):
                imgg = pygame.image.load(ubix).convert_alpha()
                imagss.append(imgg)

        return imagss

class Refreskera_HNDR():
    def __init__(self,juego):
        self.juego = juego
        self.lista_refreskera = []
        self.ubi_refrescos_tiesos = './Assets/texturas/7UPs/'
        self.ubi_refrescos_tiesos = './Assets/texturas/7UPs/animados/'
        Dame_SpritE = self.Dame_SpritE
        
        Dame_SpritE(Sprite7up(juego))
        Dame_SpritE(SodAnimation(juego))

    def Updateo(self):
        [sprite.Updateo() for sprite in self.lista_refreskera]
    def Dame_SpritE(self,sprite):
        self.lista_refreskera.append(sprite)