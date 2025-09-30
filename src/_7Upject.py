from VarMamis import *
import os 
from collections import deque
class Sprite7up:
    def __init__(self, juego, ubi, pos=(1.5, 1.5), escala=1.0, shifteo=0.0):
        self.juego = juego; self.obsr = juego.obsrvr
        self.x, self.y = pos
        self.image = pygame.image.load(ubi).convert_alpha()
        self.escala = escala; self.shifteo = shifteo
        self.distancia = float('inf') 
        self.visible = True
        self.grid_pos= None

    def get_sprite_projection(self):
            px, py = self.obsr.j_pos_x / cell_tamano, self.obsr.j_pos_y / cell_tamano
            dir_x, dir_y = self.obsr.get_dir_vector()
            plane_x, plane_y = self.obsr.get_plane_vector()

            sprite_dx, sprite_dy = self.x - px, self.y - py
            self.distancia = math.hypot(sprite_dx, sprite_dy)

            inv_det = 1.0 / (plane_x * dir_y - dir_x * plane_y) if (plane_x * dir_y - dir_x * plane_y) != 0 else 0
            if inv_det == 0: return None
            
            transform_x = inv_det * (dir_y * sprite_dx - dir_x * sprite_dy)
            transform_y = inv_det * (-plane_y * sprite_dx + plane_x * sprite_dy)

            if transform_y <= 0: return None
            
            # afinacion perspectiva
            PERSPEC_INTENSIF = 1.4
            distancia_chida  = transform_y ** PERSPEC_INTENSIF
            sprite_height = abs(int(PANTALLA_DIST / distancia_chida)) * self.escala
            
            MAX_SPRITE_HEIGHT = RES[1] * 4
            if sprite_height > MAX_SPRITE_HEIGHT: sprite_height = MAX_SPRITE_HEIGHT
            
            v_offset = int(sprite_height * self.shifteo) + self.obsr.varriba
            draw_start_y = max(0, -sprite_height // 2 + PANTALLA_MITAD_HIGH + v_offset)
            draw_end_y = min(RES[1] - 1, sprite_height // 2 + PANTALLA_MITAD_HIGH + v_offset)

            sprite_width = sprite_height * (self.image.get_width() / self.image.get_height()) if self.image.get_height() > 0 else 0
            sprite_screen_x = int(PANTALLA_MITAD_WEED * (1 + transform_x / transform_y))
            draw_start_x = max(0, -sprite_width // 2 + sprite_screen_x)
            draw_end_x = min(RES[0] - 1, sprite_width // 2 + sprite_screen_x)
            
            return (self.distancia, self.image, (draw_start_x, draw_start_y), (draw_end_x, draw_end_y), (sprite_width, sprite_height))
        
    def update(self, delta):
        pass
class C_Interaccion(Sprite7up):
    def __init__(self, juego, ubi, pos, escala=1.0, shifteo=0.0, colisionO_=1.0):
        super().__init__(juego, ubi, pos, escala, shifteo)
        self.colisionO_ = colisionO_
        self.estan_cercA_ = False

    def update(self, delta):
        if self.distancia < self.colisionO_:
            self.estan_cercA_ = True
        else:
            self.estan_cercA_ = False

class CollKtablesS(C_Interaccion):
    def __init__(self, juego, ubi, pos, escala=1.0, shifteo=0.0, colisionO_=0.8):
        super().__init__(juego, ubi, pos, escala, shifteo, colisionO_)

    def update(self, delta):
        super().update(delta) 
        if self.visible and self.estan_cercA_:
            self.collect()
    
    def collect(self):
        self.visible = False
        self.juego.vibR.coll_ch.play(self.juego.vibR.collektr)
        print("Agarraste item!!")

class Soda_Pop(C_Interaccion):
    def __init__(self, juego, ubi, pos, escala=1.0, shifteo=0.0, colisionO_=1.2, info_messages=[]):
        super().__init__(juego, ubi, pos, escala, shifteo, colisionO_)
        self.info_messages = info_messages

class SodAnimation(Sprite7up):
    def __init__(self, juego, ubi, pos=(1.5, 1.5), escala=1.0, shifteo=0.0, anim_tiempo=120):
        self.path = ubi.rsplit('/', 1)[0]
        self.images = self.get_images(self.path) # pon ern fgila las imagenes
        ubi_primera_toma = os.path.join(self.path, sorted(os.listdir(self.path), key=lambda x: int(x.split('.')[0]))[0])

        super().__init__(juego, ubi_primera_toma, pos, escala, shifteo)
        

        self.anim_time = anim_tiempo
        self.anim_time_prev = pygame.time.get_ticks()

    def update(self, delta):

        time_now = pygame.time.get_ticks()
        if time_now - self.anim_time_prev > self.anim_time:
            self.anim_time_prev = time_now
            self.images.rotate(-1)
            
            self.image = self.images[0]

    def get_images(self, path):
        images = deque()
        archivos_ordena2 = sorted(os.listdir(path), key=lambda x: int(x.split('.')[0]))
        
        for file_name in archivos_ordena2:
            img_path = os.path.join(path, file_name)
            img = pygame.image.load(img_path).convert_alpha()
            images.append(img)
            
        return images
class Refreskera_HNDR:
    def __init__(self, juego):
        self.juego = juego
        self.lista_refreskera = []

    def Dame_SpritE(self, sprite):
        self.lista_refreskera.append(sprite)
    
    def update(self, delta):
        for sprite in self.lista_refreskera:
            sprite.update(delta)
        
