from VarMamis import *

class ObjTexturizadRndr:
    def __init__(self,juego):
        self.juego = juego
        self.pantalla = juego.pantalla
        self.ubi_textrs = './Assets/texturas/'
        self.ubi_pared_textrs = './Assets/texturas/paredes/'
        self.pared_texturas = self.Cargar_Pared_Texturas()
        self.techo_textr      = self.Get_Textura(self.ubi_textrs + 'techo_o_cielo/techo4.jpg',(RES[0],RES[1] // 2))
        self.techo_offset = 0
        

    def Techo_Piso(self):
      # Piso
        pygame.draw.rect(self.pantalla,PISO,(0,RES[1] // 2,RES[0],RES[1] // 2))
      # Techo respecto a obsrvr
        self.techo_offset = int(-self.juego.obsrvr.angulo_rot / PI2 * RES[0]) % RES[0]
      # 7u7
        self.pantalla.blit(self.techo_textr, (self.techo_offset, 0))
        self.pantalla.blit(self.techo_textr, (self.techo_offset - RES[0], 0))
        self.pantalla.blit(self.techo_textr, (self.techo_offset + RES[0], 0))
        
        
    @staticmethod
    def Get_Textura(ubi,res=(TAMANO_TEXTURA,TAMANO_TEXTURA)):
        textura = pygame.image.load(ubi).convert_alpha()
        return pygame.transform.scale(textura,res)
    
    def Cargar_Pared_Texturas(self):
        return{
            1: self.Get_Textura(self.ubi_pared_textrs + '22.png'),
            2: self.Get_Textura(self.ubi_pared_textrs + '33.png'),
            3: self.Get_Textura(self.ubi_pared_textrs + '5.png'),
            4: self.Get_Textura(self.ubi_pared_textrs + '44.png'),
            5: self.Get_Textura(self.ubi_pared_textrs + '7.png')

        }