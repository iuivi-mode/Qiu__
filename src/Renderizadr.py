# Renderizadr.py

import pygame
import numpy as npy
from numba import jit
import math
from VarMamis import *
@jit(nopython=True, fastmath=True)
def Mundo_Office(player_pos, player_dir, player_plane, map_grid,
                 wall_textures_atlas, piso_array, techo_array,
                 piso_width, piso_height, techo_width, techo_height,cell_tamano,
                 MAX_FOG_DISTANCE,verticalis):

    res_w, res_h = RES
    p_mitad_high = res_h // 2
    screen_array = npy.zeros((res_w, res_h, 3), dtype=npy.uint8)
    z_buffer = npy.full(res_w, 1e10, dtype=npy.float64)

    linea_horizonte = p_mitad_high + int(verticalis)
    PLAYER_HEIGHT_GRID = 0.5
    piso_img_scala = piso_width / cell_tamano
    techo_img_scala = techo_width / cell_tamano

    for x in range(res_w):
        camera_x = 2 * x / res_w - 1
        ray_dir_x = player_dir[0] + player_plane[0] * camera_x
        ray_dir_y = player_dir[1] + player_plane[1] * camera_x

        # Floor and ceiling casting remains the same
        for y in range(linea_horizonte, res_h):
            p = y - linea_horizonte 
            if p == 0: continue
            
            # The rest of the floor/ceiling logic remains mostly the same
            dist_grid = (PLAYER_HEIGHT_GRID * PANTALLA_DIST) / p
            dist_grid /= (player_dir[0] * ray_dir_x + player_dir[1] * ray_dir_y)
            
            brightness = 1.0
            if DISTANCIA_FOGG > 0:
                fog_factor = dist_grid / DISTANCIA_FOGG
                if fog_factor > 1.0: fog_factor = 1.0
                brightness = 1.0 - fog_factor

            world_x = player_pos[0] + dist_grid * ray_dir_x
            world_y = player_pos[1] + dist_grid * ray_dir_y
            p_tex_x = int(world_x * piso_img_scala) % piso_width
            p_tex_y = int(world_y * piso_img_scala) % piso_height
            t_tex_x = int(world_x * techo_img_scala) % techo_width
            t_tex_y = int(world_y * techo_img_scala) % techo_height
            piso_color = piso_array[p_tex_y, p_tex_x]
            techo_color = techo_array[t_tex_y, t_tex_x]

            if 0 <= y < res_h:
                screen_array[x, y, 0] = int(piso_color[0] * brightness)
                screen_array[x, y, 1] = int(piso_color[1] * brightness)
                screen_array[x, y, 2] = int(piso_color[2] * brightness)

            # Symmetrical ceiling position from the new horizon
            c_y = 2 * linea_horizonte - y
            if 0 <= c_y < res_h:
                screen_array[x, c_y, 0] = int(techo_color[0] * brightness)
                screen_array[x, c_y, 1] = int(techo_color[1] * brightness)
                screen_array[x, c_y, 2] = int(techo_color[2] * brightness)

        # Wall casting
        map_x = int(player_pos[0])
        map_y = int(player_pos[1])

        delta_dist_x = abs(1 / ray_dir_x) if ray_dir_x != 0 else 1e30
        delta_dist_y = abs(1 / ray_dir_y) if ray_dir_y != 0 else 1e30
        
        step_x, side_dist_x = (-1, (player_pos[0] - map_x) * delta_dist_x) if ray_dir_x < 0 else (1, (map_x + 1.0 - player_pos[0]) * delta_dist_x)
        step_y, side_dist_y = (-1, (player_pos[1] - map_y) * delta_dist_y) if ray_dir_y < 0 else (1, (map_y + 1.0 - player_pos[1]) * delta_dist_y)

        hit = 0
        side = 0
        MAX_STEPS = 80
        for _ in range(MAX_STEPS):
            if side_dist_x < side_dist_y:
                side_dist_x += delta_dist_x; map_x += step_x; side = 0
            else:
                side_dist_y += delta_dist_y; map_y += step_y; side = 1
            
            if 0 <= map_y < map_grid.shape[0] and 0 <= map_x < map_grid.shape[1]:
                # MODIFICATION: Check the texture_id (first element) of the cell
                if map_grid[map_y, map_x, 0] > 0:
                    hit = 1; break
            else:
                break
            
        if hit:
            perp_wall_dist = (side_dist_x - delta_dist_x) if side == 0 else (side_dist_y - delta_dist_y)
            if perp_wall_dist < 0.01:
                perp_wall_dist = 0.01
            
            z_buffer[x] = perp_wall_dist
            
            wall_data = map_grid[map_y, map_x]
            texture_id = int(wall_data[0])
            height_scale = wall_data[1]
            floor_gap_scale = wall_data[2]
            
            line_height_full = int(PANTALLA_DIST / perp_wall_dist) if perp_wall_dist > 0 else 0

            scaled_height = int(line_height_full * height_scale)
            floor_gap = int(line_height_full * floor_gap_scale)
            
            wall_bottom_on_screen = linea_horizonte + line_height_full // 2
            
            draw_end = wall_bottom_on_screen - floor_gap
            draw_start = draw_end - scaled_height

            draw_start_clamped = max(0, draw_start)
            draw_end_clamped = min(res_h - 1, draw_end)

            brightness = 1.0
            if MAX_FOG_DISTANCE > 0:
                fog_factor = perp_wall_dist / MAX_FOG_DISTANCE
                if fog_factor > 1.0: fog_factor = 1.0
                brightness = 1.0 - fog_factor

            if scaled_height > 0:
                tex_index = texture_id - 1
                if not (0 <= tex_index < len(wall_textures_atlas)): tex_index = 0
                
                wall_x = (player_pos[1] + perp_wall_dist * ray_dir_y) if side == 0 else (player_pos[0] + perp_wall_dist * ray_dir_x)
                wall_x -= math.floor(wall_x)
                
                tex_x = int(wall_x * TAMANO_TEXTURA)
                if (side == 0 and ray_dir_x > 0) or (side == 1 and ray_dir_y < 0): tex_x = TAMANO_TEXTURA - tex_x - 1

                if scaled_height > 0:
                    tex_step = TAMANO_TEXTURA / scaled_height
                else:
                    tex_step = 0 # NUNCA LLEGAR  A CEROTE
                tex_pos = (draw_start_clamped - draw_start) * tex_step
                
                for y in range(draw_start_clamped, draw_end_clamped):
                    tex_y = int(tex_pos) % TAMANO_TEXTURA
                    tex_pos += tex_step
                    color = wall_textures_atlas[tex_index, tex_x, tex_y]
                    if side == 1: color = npy.array([color[0]//2, color[1]//2, color[2]//2], dtype=npy.uint8)
                    
                    fogged_r = int(color[0] * brightness)
                    fogged_g = int(color[1] * brightness)
                    fogged_b = int(color[2] * brightness)
                    
                    screen_array[x, y, 0] = fogged_r
                    screen_array[x, y, 1] = fogged_g
                    screen_array[x, y, 2] = fogged_b
                
    return screen_array, z_buffer

class Renderer:
    def __init__(self, juego):
        self.juego = juego
        self.pantalla = juego.pantalla
        self.unitalla = (TAMANO_TEXTURA,TAMANO_TEXTURA)
        
        self.uniscala =(self.unitalla[0] * AMPLIAR_TEXTURA,self.unitalla[1] * AMPLIAR_TEXTURA)
        wall_files = ['./Assets/texturas/paredes/6.png', './Assets/texturas/paredes/peee.jpg', './Assets/texturas/paredes/pareee.jpg', './Assets/texturas/paredes/tile.jpg', './Assets/texturas/paredes/pel.jpg']
        wall_arrays = [pygame.surfarray.array3d(pygame.transform.scale(pygame.image.load(f).convert(),self.unitalla)) for f in wall_files]
        self.wall_textures_atlas = npy.stack(wall_arrays, axis=0)
        
        piso_img_original = pygame.image.load('./Assets/texturas/piso/alfam.jpg').convert()
        piso_img_resized = pygame.transform.scale(piso_img_original,self.uniscala )
        self.piso_array = npy.transpose(pygame.surfarray.array3d(piso_img_resized), (1, 0, 2))
        self.piso_width, self.piso_height = piso_img_resized.get_size()

        techo_img_original = pygame.image.load('./Assets/texturas/techo_o_cielo/techo.jpg').convert()
        techo_img_resized = pygame.transform.scale(techo_img_original,self.uniscala)
        self.techo_array = npy.transpose(pygame.surfarray.array3d(techo_img_resized), (1, 0, 2))
        self.techo_width, self.techo_height = techo_img_resized.get_size()
        
    def render(self):
        map_grid_lista = self.juego.mapa.gridd
        filas,cols = len(map_grid_lista),len(map_grid_lista[0]) if map_grid_lista else (0,0)
        map_grid = npy.array(map_grid_lista, dtype=npy.float32).reshape((filas,cols,3))

        # if not map_grid.any():
        #     self.pantalla.fill((0, 0, 0))
        #     return

        player_pos = npy.array([self.juego.obsrvr.j_pos_x / cell_tamano, self.juego.obsrvr.j_pos_y / cell_tamano])
        player_angle = self.juego.obsrvr.angulo_rot
        player_dir = npy.array([math.cos(player_angle), math.sin(player_angle)])
        cam_scala = math.tan(MEDIO_FOV)
        player_plane = npy.array([player_dir[1], -player_dir[0]]) * cam_scala
        
        screen_array, self.z_buffer = Mundo_Office(player_pos, player_dir, player_plane, map_grid,
                                                  self.wall_textures_atlas, self.piso_array, self.techo_array,
                                                  self.piso_width, self.piso_height, self.techo_width,
                                                  self.techo_height,cell_tamano * 0.16,DISTANCIA_FOGG,self.juego.obsrvr.verticalia)

        surf = pygame.surfarray.make_surface(screen_array)
        self.pantalla.blit(surf, (0, 0))
        self.render_sprites()

    def render_sprites(self):
        sprites = sorted([s.get_sprite_projection() for s in self.juego.refreskera.lista_refreskera if s.visible],
                         key=lambda x: x[0] if x else -1, reverse=True)

        for item in sprites:
            if not item: continue
            dist, image, start_pos, end_pos, size = item
            
            sprite_width, sprite_height = size
            if sprite_width < 1 or sprite_height < 1: continue
            
            start_x, start_y = start_pos
            end_x, _ = end_pos
            
            tex_width, tex_height = image.get_size()
            sprite_screen_x = (start_x + end_x) / 2 + (sprite_width - (end_x - start_x)) / 2

            for x in range(int(start_x), int(end_x)):
                if 0 <= x < RES[0] and dist < self.z_buffer[x]:

                    crudo_start_x = sprite_screen_x - sprite_width / 2
                    tex_x = int((x - crudo_start_x) * tex_width / sprite_width)
  
                    if 0 <= tex_x < tex_width:
                        texture_column = image.subsurface(tex_x, 0, 1, tex_height)
                        scaled_column = pygame.transform.scale(texture_column, (1, int(sprite_height)))
                        self.pantalla.blit(scaled_column, (x, start_y))