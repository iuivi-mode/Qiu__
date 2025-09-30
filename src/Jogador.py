# Jogador.py

from VarMamis import *

class Jugador:
    def __init__(self):
        self.j_pos_x = RES[0] / 2
        self.j_pos_y = RES[1] / 2
        self.j_radio = 12
        
        self.angulo_rot = 0
        self.direccion_cambio = 0
        self.direccion_camino = 0
        
        # Speeds are now in units-per-second
        self.velo_movimiento = JGDR_VELO
        self.velo_rota = 3.0 * RADNT
        
        self.varriba = 0
        self.varriba_velo = 200
    def Update_Ubi(self, mapa, delta):
            keys = pygame.key.get_pressed()
            
            self.direccion_cambio = 0
            self.direccion_camino = 0
            
            if keys[pygame.K_RIGHT]:
                self.direccion_cambio = 1
            if keys[pygame.K_LEFT]:
                self.direccion_cambio = -1
            if keys[pygame.K_UP]:
                self.direccion_camino = 1
            if keys[pygame.K_DOWN]:
                self.direccion_camino = -1
            if keys[pygame.K_u]:
                self.varriba += self.varriba_velo * delta
            if keys[pygame.K_j]:
                self.varriba -= self.varriba_velo * delta
            
            self.varriba = max(-250, min(250, self.varriba))
                
            self.angulo_rot += self.direccion_cambio * self.velo_rota
            self.angulo_rot %= PI2 
                
            direccion_movi = self.direccion_camino * self.velo_movimiento * delta
            
            dx = math.cos(self.angulo_rot) * direccion_movi
            dy = math.sin(self.angulo_rot) * direccion_movi

            # --- NEW & IMPROVED COLLISION LOGIC ---
            # We check the future position of the player's "edge" based on its radius,
            # preventing the center point from getting too close to a wall.
            
            # Separately check and apply X-axis movement
            if not mapa.Pared_(self.j_pos_x + dx + (self.j_radio if dx > 0 else -self.j_radio), self.j_pos_y):
                self.j_pos_x += dx
                
            # Separately check and apply Y-axis movement
            if not mapa.Pared_(self.j_pos_x, self.j_pos_y + dy + (self.j_radio if dy > 0 else -self.j_radio)):
                self.j_pos_y += dy

            map_height_px = len(mapa.gridd) * cell_tamano
            if map_height_px == 0: return 
            map_width_px = len(mapa.gridd[0]) * cell_tamano

            #toroide
            self.j_pos_x %= map_width_px
            self.j_pos_y %= map_height_px
                    
    def En_MiniMap(self, pantalla, scala):
        # Convert pixel coordinates to grid coordinates for drawing
        grid_x = self.j_pos_x / cell_tamano
        grid_y = self.j_pos_y / cell_tamano

        scala_x = grid_x * cell_tamano * scala
        scala_y = grid_y * cell_tamano * scala
        
        pygame.draw.circle(pantalla, (255, 23, 0), (scala_x, scala_y), self.j_radio * scala)
        
        linea_vista = 80 * scala
        pygame.draw.line(pantalla, (255, 0, 0), (scala_x, scala_y),
                         (scala_x + math.cos(self.angulo_rot) * linea_vista,
                          scala_y + math.sin(self.angulo_rot) * linea_vista))

    def get_dir_vector(self):
        return (math.cos(self.angulo_rot), math.sin(self.angulo_rot))

    def get_plane_vector(self):
        dir_x, dir_y = self.get_dir_vector()
        cam_scala = math.tan(MEDIO_FOV)
        return (dir_y * cam_scala, -dir_x * cam_scala)