from VarMamis import *
from ConwayMapYMiniMap import Simulatio, Mapaa
from Jogador import Jugador
from TexObjRender import *

# Rejilla
grid_simu      = Simulatio(RES,cell_tamano)
fila_cols      = grid_simu.Cuantas_Filas_Col()

def Normalizar_Angulo(angulo):
    angulo = angulo % (PI2)
    if angulo <= 0:
        angulo = (PI2) + angulo
    return angulo

def distancia_between(x1,y1,x2,y2):
    return math.sqrt((x2-x1)*(x2 - x1) + (y2-y1)*(y2-y1))

class Ray:
    def __init__(self,ang,jugador,mapa):
        self.angulo_rayo    = Normalizar_Angulo(ang)
        self.jugadr:Jugador = jugador
        self.map:   Mapaa   = mapa
        
        self.viendo_abajo   = self.angulo_rayo > 0 and self.angulo_rayo < math.pi
        self.viendo_arriba  = not self.viendo_abajo
        self.viendo_dere    = self.angulo_rayo < 0.5 * math.pi or self.angulo_rayo > 1.5 * math.pi
        self.viendo_izq     = not self.viendo_dere
        
        self.pared_hit_x    = 0
        self.pared_hit_y    = 0
        
        self.distancia      = 0
        self.color          = 255
        
        #para texturas idk
        self.hit_vertical = False
    

    def Emitir(self):
        # Checkeo HorizontaL
        found_pared_horiz = False
        horizont_hit_x = 0
        horizont_hit_y = 0
        
        
        if self.angulo_rayo != 0 and self.angulo_rayo != math.pi:
            if self.viendo_arriba:
                primera_inter_y = (self.jugadr.j_pos_y // cell_tamano) * cell_tamano - 0.01
            else: # viendo_abajo
                primera_inter_y = (self.jugadr.j_pos_y // cell_tamano) * cell_tamano + cell_tamano
            
            primera_inter_x = self.jugadr.j_pos_x + (primera_inter_y - self.jugadr.j_pos_y) / math.tan(self.angulo_rayo)
            
            ya = -cell_tamano if self.viendo_arriba else cell_tamano
            xa = ya / math.tan(self.angulo_rayo)

            sig_horizont_x = primera_inter_x
            sig_horizont_y = primera_inter_y 

            while True:
                if sig_horizont_x < 0 or sig_horizont_x > RES[0] or sig_horizont_y < 0 or sig_horizont_y > RES[1]:
                    break
                
                if self.map.Pared_(sig_horizont_x, sig_horizont_y):
                    found_pared_horiz = True
                    horizont_hit_x = sig_horizont_x
                    horizont_hit_y = sig_horizont_y
                    break
                else:
                    sig_horizont_x += xa
                    sig_horizont_y += ya

        # checkeo vertical
        found_pared_vertical = False
        vertical_hit_x = 0
        vertical_hit_y = 0
        
        
        if self.angulo_rayo != (math.pi / 2) and self.angulo_rayo != (1.5 * math.pi):
            if self.viendo_izq:
                primera_inter_x = (self.jugadr.j_pos_x // cell_tamano) * cell_tamano - 0.01
            else: # viendo_derecha
                primera_inter_x = (self.jugadr.j_pos_x // cell_tamano) * cell_tamano + cell_tamano

            primera_inter_y = self.jugadr.j_pos_y + (primera_inter_x - self.jugadr.j_pos_x) * math.tan(self.angulo_rayo)
            
            xa = -cell_tamano if self.viendo_izq else cell_tamano
            ya = xa * math.tan(self.angulo_rayo)

            sig_verti_x = primera_inter_x
            sig_verti_y = primera_inter_y
            
            while True:
                # Que este en rango 
                if sig_verti_x < 0 or sig_verti_x > RES[0] or sig_verti_y < 0 or sig_verti_y > RES[1]:
                    break

                if self.map.Pared_(sig_verti_x, sig_verti_y):
                    found_pared_vertical = True
                    vertical_hit_x = sig_verti_x
                    vertical_hit_y = sig_verti_y
                    break
                else:
                    sig_verti_x += xa
                    sig_verti_y += ya

        # Comparacion entre grid vertical y horizontal
        distancia_horz = math.inf
        distancia_vert = math.inf

        if found_pared_horiz:
            distancia_horz = distancia_between(self.jugadr.j_pos_x, self.jugadr.j_pos_y, horizont_hit_x, horizont_hit_y)
        
        if found_pared_vertical:
            distancia_vert = distancia_between(self.jugadr.j_pos_x, self.jugadr.j_pos_y, vertical_hit_x, vertical_hit_y)

        # Quien llego primero?
        if distancia_horz < distancia_vert:
            self.pared_hit_x = horizont_hit_x
            self.pared_hit_y = horizont_hit_y
            self.distancia   = distancia_horz
            #self.color       = 20
            self.hit_vertical = False # fue primero horizontal
        else:
            self.pared_hit_x = vertical_hit_x
            self.pared_hit_y = vertical_hit_y
            self.distancia   = distancia_vert
            #self.color       = 255
            self.hit_vertical = True
        
        nivel_luz = 60
        self.distancia *= math.cos(self.jugadr.angulo_rot - self.angulo_rayo) # Anti efecto fish eye , se puede quitar xd 
        self.color *= (nivel_luz / self.distancia)  
        if self.color >= 255:
            self.color = 255
        elif self.color <= 0 :
            self.color = 0
            
    def Render_Lasser(self,pantalla):
        # temporal
        pygame.draw.line(pantalla,
                         (230,25,240),
                         (self.jugadr.j_pos_x,self.jugadr.j_pos_y),
                         (self.pared_hit_x,self.pared_hit_y)) # Pa donde observa?
        
class RayCastaman:
    def __init__(self,jugadorr,mapaaa, obj_render:ObjTexturizadRndr):
        self.lassers = []
        self.jugadr  = jugadorr
        self.mapaa   = mapaaa
        self.obj_ren =obj_render #textura pared
        
        self.pal_render = []

        
    def Emision_Lassers(self): 
        self.lassers = []
        angulo_lassr = (self.jugadr.angulo_rot - MEDIO_FOV)
        for lasr in range(NUM_RAYS):
            lassr = Ray(angulo_lassr,self.jugadr,self.mapaa)
            lassr.Emitir()
            self.lassers.append(lassr)
            
            angulo_lassr += DELTA_ANGUL
            
# RayCastrr.py -> inside the RayCastaman class

    def Procesar_Objs(self,sprites):
        self.pal_render = []
        Conta_3D = 0 
        for laser in self.lassers:
            textura_id = self.mapaa.Dame_Textura_ID(laser.pared_hit_x,laser.pared_hit_y)
            if textura_id > 0:
                distancia = laser.distancia
                if distancia == 0: distancia = 0.0001
                
                altura_linea = (cell_tamano / distancia) * PANTALLA_DIST
                if altura_linea >= RES[1]: altura_linea = RES[1]
                
                textura_aplicar = self.obj_ren.pared_texturas[textura_id]
                
                if laser.hit_vertical:
                    texr_offset = int(laser.pared_hit_y % TAMANO_TEXTURA)
                else:
                    texr_offset = int(laser.pared_hit_x % TAMANO_TEXTURA)
                
                cacho_pared = textura_aplicar.subsurface(texr_offset,0,1,TAMANO_TEXTURA)
                cacho_pared = pygame.transform.scale(cacho_pared,(RAY_RES,altura_linea))

                # --- NEW ADVANCED SHADING LOGIC ---

                # 1. Start with full brightness
                brightness = 1.0

                # 2. Directional Shading: Make vertical walls (N/S) 20% darker
                if laser.hit_vertical:
                    brightness *= 0.8 

                # 3. Edge Shading: Darken the edges of blocks for more definition
                # Get the fractional part of where the ray hit the wall cell
                hit_frac_x = laser.pared_hit_x % cell_tamano
                hit_frac_y = laser.pared_hit_y % cell_tamano
                edge_threshold = 4 # How many pixels wide the edge shadow is
                
                if not laser.hit_vertical and (hit_frac_y < edge_threshold or hit_frac_y > cell_tamano - edge_threshold):
                    brightness *= 0.7
                if laser.hit_vertical and (hit_frac_x < edge_threshold or hit_frac_x > cell_tamano - edge_threshold):
                    brightness *= 0.7

                # 4. Distance Shading (Fog): Darken based on distance
                max_dist = 1800 # The distance at which walls become almost black
                fog_factor = min(distancia, max_dist) / max_dist
                brightness *= (1 - fog_factor)

                # Clamp brightness between 0 and 1, then convert to 0-255 scale
                brightness = max(0, min(1, brightness))
                final_shade = int(255 * brightness)

                # Apply the final calculated shade to the wall slice
                shading_color = (final_shade, final_shade, final_shade)
                cacho_pared.fill(shading_color, special_flags=pygame.BLEND_RGB_MULT)

                # --- END OF SHADING LOGIC ---
                
                render_pos =(Conta_3D * RAY_RES,(RES[1] / 2) - (altura_linea / 2) + self.jugadr.varriba)
                self.pal_render.append((distancia,cacho_pared,render_pos))
            Conta_3D += 1

        # Sprite processing (remains the same)
        for refresco in sprites:
            render_dat = refresco.Updateo()
            if render_dat:
                self.pal_render.append(render_dat)
        
        self.pal_render.sort(key=lambda x: x[0],reverse=True)
    
    
    def Render_lasseris(self,pantalla):
        for dist,superfi,pos in self.pal_render:
            pantalla.blit(superfi,pos)
