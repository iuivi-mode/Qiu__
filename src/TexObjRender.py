from VarMamis import *

# TexObjRender.py

@jit(nopython=True, fastmath=True)
def Cast_Full_VRGIZZA(jugdr_pos, jugdr_dir, jugdr_cam, piso_array, techo_array, res, p_dist,
                      piso_width, piso_height, techo_width, techo_height, redux):
    
    # Define scaled dimensions for the output array
    scaled_width = res[0] // redux
    scaled_height = res[1] // redux
    p_mitad_high_scaled = (res[1] // 2) // redux
    
    # Create one array for the entire scaled screen
    full_pixels = npy.zeros((scaled_width, scaled_height, 3), dtype=npy.uint8)
    
    ALTURA_JUGDR = cell_tamano / 2.0
    piso_img_scala = piso_width / cell_tamano
    techo_img_scala = techo_width / cell_tamano
    
    # Loop over every row in the scaled screen
    for y_s in range(scaled_height):
        # Map the scaled y-coordinate back to the full-resolution y-coordinate
        y = y_s * redux
        
        # --- CEILING LOGIC ---
        if y < res[1] // 2:
            if (res[1] - 2 * y) == 0: continue # Avoid division by zero at horizon
            distancia = (p_dist * ALTURA_JUGDR) / (res[1] - 2 * y)
            
            start_x = jugdr_pos[0] + distancia * (jugdr_dir[0] - jugdr_cam[0])
            start_y = jugdr_pos[1] + distancia * (jugdr_dir[1] - jugdr_cam[1])
            end_x = jugdr_pos[0] + distancia * (jugdr_dir[0] + jugdr_cam[0])
            end_y = jugdr_pos[1] + distancia * (jugdr_dir[1] + jugdr_cam[1])

            for x_s in range(scaled_width):
                x = x_s * redux
                actual_x = start_x + (end_x - start_x) * x / res[0]
                actual_y = start_y + (end_y - start_y) * x / res[0]
                
                tex_x = int(actual_x * techo_img_scala % techo_width)
                tex_y = int(actual_y * techo_img_scala % techo_height)
                full_pixels[x_s, y_s] = techo_array[tex_x, tex_y]

        # --- FLOOR LOGIC ---
        else:
            distancia = (p_dist * ALTURA_JUGDR) / (2 * y - res[1])

            start_x = jugdr_pos[0] + distancia * (jugdr_dir[0] - jugdr_cam[0])
            start_y = jugdr_pos[1] + distancia * (jugdr_dir[1] - jugdr_cam[1])
            end_x = jugdr_pos[0] + distancia * (jugdr_dir[0] + jugdr_cam[0])
            end_y = jugdr_pos[1] + distancia * (jugdr_dir[1] + jugdr_cam[1])

            for x_s in range(scaled_width):
                x = x_s * redux
                actual_x = start_x + (end_x - start_x) * x / res[0]
                actual_y = start_y + (end_y - start_y) * x / res[0]
                
                tex_x = int(actual_x * piso_img_scala % piso_width)
                tex_y = int(actual_y * piso_img_scala % piso_height)
                full_pixels[x_s, y_s] = piso_array[tex_x, tex_y]

    return full_pixels

class ObjTexturizadRndr:
    def __init__(self,juego):
        self.juego = juego
        self.pantalla = juego.pantalla
        self.ubi_textrs = './Assets/texturas/'
        self.ubi_pared_textrs = './Assets/texturas/paredes/'
        self.pared_texturas = self.Cargar_Pared_Texturas()
        
        self.techo_textr = self.Get_Textura(self.ubi_textrs + 'techo_o_cielo/techon.jpg', (RES[0], PANTALLA_MITAD_HIGH))
        self.techo_mod   = 'techo_oficina'
        self.techo_array = pygame.surfarray.array3d(self.techo_textr)
        self.techo_textura_width = self.techo_textr.get_width()
        self.techo_textura_height = self.techo_textr.get_height()
        
        piso_img = self.Get_Textura(self.ubi_textrs + 'piso/pisonn.png') 
        self.piso_array = pygame.surfarray.array3d(piso_img)
        self.piso_textura_width = piso_img.get_width()   
        self.piso_textura_height = piso_img.get_height() 
# TexObjRender.py -> in the ObjTexturizadRndr class

    def Techo_Piso(self):

        redux = 2 # numeros mayores bajan calidad aumentan fps
        jugdr_pos = npy.array([self.juego.obsrvr.j_pos_x, self.juego.obsrvr.j_pos_y])
        jugdr_angulo = self.juego.obsrvr.angulo_rot
        jugdr_dir = npy.array([math.cos(jugdr_angulo), math.sin(jugdr_angulo)])
        cam_scala = math.tan(MEDIO_FOV)
        jugdr_cam = npy.array([jugdr_dir[1], -jugdr_dir[0]]) * cam_scala

        active_techo_array = self.techo_array if self.techo_mod == 'techo_oficina' else self.sky_array # Assuming you name your sky array self.sky_array
        
        full_pixls = Cast_Full_VRGIZZA(jugdr_pos, jugdr_dir, jugdr_cam, self.piso_array, active_techo_array,
                                       RES, PANTALLA_DIST, self.piso_textura_width, self.piso_textura_height,
                                       self.techo_textura_width, self.techo_textura_height, redux)

        degradado_quality = pygame.surfarray.make_surface(full_pixls)
        VIEW_SCALED = pygame.transform.scale(degradado_quality, RES)
        self.pantalla.blit(VIEW_SCALED, (0, 0))

    @staticmethod
    def Get_Textura(ubi,res=(TAMANO_TEXTURA,TAMANO_TEXTURA)):
        textura = pygame.image.load(ubi).convert_alpha()
        return pygame.transform.scale(textura,res)
    
    def Cargar_Pared_Texturas(self):
        return{
            1: self.Get_Textura(self.ubi_pared_textrs + '6.png'),
            2: self.Get_Textura(self.ubi_pared_textrs + 'pareee.jpg'),
            3: self.Get_Textura(self.ubi_pared_textrs + '88.png'),
            4: self.Get_Textura(self.ubi_pared_textrs + 'peee.jpg'),
            5: self.Get_Textura(self.ubi_pared_textrs + '777.png')

        }