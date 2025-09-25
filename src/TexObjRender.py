from VarMamis import *


class ObjTexturizadRndr:
    def __init__(self,juego):
        self.juego = juego
        self.pantalla = juego.pantalla
        self.ubi_textrs = './Assets/texturas/'
        self.ubi_pared_textrs = './Assets/texturas/paredes/'
        self.pared_texturas = self.Cargar_Pared_Texturas()
        
        scala_techo = 2.3
        scala_piso = 1.0
        techo_size = (int(RES[0] * scala_techo), int((RES[1] // 2) * scala_techo))
        piso_size = (int(RES[0] * scala_piso), int((RES[1] // 2) * scala_piso))   
        
        self.techo_textr      = self.Get_Textura(self.ubi_textrs + 'techo_o_cielo/nochh.jpg',(RES[0],RES[1] // 2))
        self.techo_offset = 0
        self.pison = self.Get_Textura(self.ubi_textrs + 'piso/pisonn.png',(RES[0],RES[1] // 2))
        self.piso_offst = 0
   
        

    def Techo_Piso(self):
      # Piso
        # pygame.draw.rect(self.pantalla,PISO,(0,RES[1] // 2,RES[0],RES[1] // 2))
      offstt = int(-self.juego.obsrvr.angulo_rot / PI2 * RES[0]) % RES[0]
      self.piso_offst = int(-self.juego.obsrvr.angulo_rot / PI2 * self.pison.get_width()) % self.pison.get_width()
      # Techo respecto a obsrvr
      self.techo_offset = int(-self.juego.obsrvr.angulo_rot / PI2 * self.techo_textr.get_width() * 0.5) % self.techo_textr.get_width()
      # 7u7
      self.pantalla.blit(self.techo_textr, (self.techo_offset - self.techo_textr.get_width(), 0))
      self.pantalla.blit(self.techo_textr, (self.techo_offset, 0))
      self.pantalla.blit(self.techo_textr, (self.techo_offset + RES[0], 0))
      
      self.pantalla.blit(self.pison, (self.piso_offst - self.pison.get_width(), PANTALLA_MITAD_HIGH))
      self.pantalla.blit(self.pison, (self.piso_offst - RES[0], PANTALLA_MITAD_HIGH))
      self.pantalla.blit(self.pison, (self.piso_offst + RES[0], PANTALLA_MITAD_HIGH))
        
        
    @staticmethod
    def Get_Textura(ubi,res=(TAMANO_TEXTURA,TAMANO_TEXTURA)):
        textura = pygame.image.load(ubi).convert_alpha()
        return pygame.transform.scale(textura,res)
    
    def Cargar_Pared_Texturas(self):
        return{
            1: self.Get_Textura(self.ubi_pared_textrs + '6.png'),
            2: self.Get_Textura(self.ubi_pared_textrs + '33.png'),
            3: self.Get_Textura(self.ubi_pared_textrs + '5.png'),
            4: self.Get_Textura(self.ubi_pared_textrs + '44.png'),
            5: self.Get_Textura(self.ubi_pared_textrs + '3.png')

        }