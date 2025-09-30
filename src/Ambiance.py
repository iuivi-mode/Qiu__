""" AQUI VA LA CLASE ENCARGADA DEL SONNIDO Y LA MUSICA 

    que es un soundviber , basicamente un orchestador del foley y sonidos
    del juego asi como de la musica dependiendo de los sucesos que acontecen

"""

import pygame as pg 

class SoundVibR:
    def __init__(self,juego):
        self.juego      = juego
        pg.mixer.init()
        
        self.obsrvr_ch  = pg.mixer.Channel(0) # Jugador
        self.ui_ch      = pg.mixer.Channel(1) # botones so UI
        self.click_ch   = pg.mixer.Channel(2) 
        self.pausa_ch   = pg.mixer.Channel(3)
        self.coll_ch    = pg.mixer.Channel(4)
        self.pop_up_txx = pg.mixer.Channel(5)

        self.ubi_vibers = './Assets/ambiance/' 
        self.collektr   = self.UBI('collect_a.wav')
        self.pasos      = self.UBI('hoveron.wav')
        self.hoveron    = self.UBI('hoveron_2.wav')
        self.clicka     = self.UBI('clicka.wav')
        self.pausa      = self.UBI('pausa_verb.wav')
        self.sountrack_ = self.UBI('dia_libre.wav','m')
        pg.mixer.music.set_volume(0.3)
    
    def UBI(self,nombre,modo='s'):
        if modo == 's':
            return pg.mixer.Sound(self.ubi_vibers + nombre)
        elif modo == 'm':
            return pg.mixer.music.load(self.ubi_vibers + nombre)
          
    def Foreva(self):
        pg.mixer.music.play(-1)
        
    def Pausa_Foreva(self):
        pg.mixer.music.pause()
        
    def Play_Otrave(self):
        pg.mixer.unpause()
        
    def Pasos(self):
        moviendo_ = self.juego.obsrvr.direccion_camino != 0
        # solo si se mueve reproducir
        if moviendo_ and not self.obsrvr_ch.get_busy():
            self.obsrvr_ch.play(self.pasos)
    
    def Pickrz(self):
        pass
    
    def Pausa_(self):
        # pausa__ = True
        if not self.pausa_ch.get_busy():
            self.pausa_ch.play(self.pausa)
    

        