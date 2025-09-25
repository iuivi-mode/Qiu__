import pygame
from VarMamis import *

""" Button Class ANtihua
class Butts():
def __init__(self, x, y, img_on, scala, img_off=None):
    hover_scala = scala * 1.3
    # cargar img y escoger tamagno
    self.img_on_normal = self.Resizio(img_on, scala)
    self.img_on_hover = self.Resizio(img_on, hover_scala)

    self.img_off_normal = None
    self.img_off_hover = None
    
    if img_off is not None:
        self.img_off_normal = self.Resizio(img_off, scala)
        self.img_off_hover = self.Resizio(img_off, hover_scala)

    self.esta_on = True
    self.rect = self.img_on_normal.get_rect()
    self.rect.topleft = (x, y)
    self.click_izq = False

def Resizio(self, img, escala):
    ancho = img.get_width()
    alto = img.get_height()
    return pygame.transform.scale(img, (int(ancho * escala), int(alto * escala)))

def Dibujalo(self, superficie):
    acto = False
    mouse_posi = pygame.mouse.get_pos()
    img_pal_render = None

    # ON\OFF img seleccion
    if self.esta_on:
        imgen_normal = self.img_on_normal
        imagen_hover = self.img_on_hover
    else:

        imgen_normal = self.img_off_normal or self.img_on_normal
        imagen_hover = self.img_off_hover or self.img_on_hover #si no hay off img ocupar la k existe


    if self.rect.collidepoint(mouse_posi): #si tocaste el boton, ampliarlo
        img_pal_render = imagen_hover 
    else:
        img_pal_render = imgen_normal 
        
    if self.rect.collidepoint(mouse_posi):
        if pygame.mouse.get_pressed()[0] == 1 and self.click_izq == False:
            self.click_izq = True
            acto = True
            if self.img_off_normal is not None:
                self.esta_on = not self.esta_on
    
    if pygame.mouse.get_pressed()[0] == 0:
        self.click_izq = False
    

    render_button_rect = img_pal_render.get_rect(center=self.rect.center)
    superficie.blit(img_pal_render, render_button_rect)
    
    return acto


"""


class Butt:
    def __init__(self,juego,x,y,weed,high,accion=None):

        self.juego =  juego
        self.rct = pygame.Rect(x,y,weed,high)
        self.acct = accion # que hara el boton?
        
        self.hoverd = False
        self.clickd = False
        self.fue_hover = False
        
    def Eventos(self,evento):
        accion_trigg = None
        mouse_pos = pygame.mouse.get_pos()

        self.hoverd = self.rct.collidepoint(mouse_pos) # hovereo?
        if self.hoverd and not self.fue_hover:
            self.juego.vibR.ui_ch.play(self.juego.vibR.hoveron)
        self.fue_hover = self.hoverd
        if self.hoverd and evento.type == pygame.MOUSEBUTTONDOWN and evento.button ==1:
            self.clickd = True
            self.juego.vibR.click_ch.play(self.juego.vibR.clicka)
            accion_trigg = self.acct
        if evento.type == pygame.MOUSEBUTTONUP and evento.button == 1:
            self.clickd = False
        return accion_trigg
    def Render_Butt(self,surfs):
        raise NotImplementedError("Cada subclase se encarga de este coto")
    
class ButtIMG(Butt):
    def __init__(self, juego, x, y,ubi,weed,high,scala,accion=None):
        imgg= pygame.iamge.load(ubi)
        weedth = int(imgg.get_width() * scala)
        highh = int(imgg.get_height() * scala)
        super().__init__(juego, x, y, weed, high, accion)
        
        # Normal y Hover versiones
        self.img_normal = pygame.transform.scale(imgg,(weedth,highh))
        hover_scala= 1.8
        self.img_hover = pygame.transform.scale(imgg,(int(weedth * hover_scala), int(highh * hover_scala)))
        self.rct.center = (x,y)
    def Render_Butt(self, surfs):
        img_2_render = self.img_hover if self.hoverd else self.img_normal
        rndr_rct = img_2_render.get_rect(center=self.rct.center)
        surfs.blit(img_2_render,rndr_rct)
        return super().Render_Butt(surfs)

class ButtText(Butt):
    def __init__(self, juego, x, y, weed, high,text,font, accion=None):
        super().__init__(juego, x, y, weed, high, accion)
        self.texto = text
        self.fontana = font
        
        self.colores ={
            'normal':NEGRO_ALPHA_MED,
            'hover' :VERDE_VALLE,
            'texto' :BLANCO_ALPHA
                
        }
        
    def Render_Butt(self, surfs):
        #return super().Render_Butt(surfs)
        bg_col = self.colores['hover'] if self.hoverd else self.colores['normal']
        pygame.draw.rect(surfs,bg_col,self.rct,border_radius=5)
        text_surf = self.fontana.render(self.texto,True,self.colores['texto'])
        text_rcto = text_surf.get_rect(center=self.rct.center)
        surfs.blit(text_surf,text_rcto)
    
class UI_BUTTS:
    def __init__(self):
        self.botones = []
    
    def Agrega_Butts(self,boton):
        self.botones.append(boton)
    
    def Accione(self,evento):
        for boton in self.botones:
            accion = boton.Eventos(evento)
            if accion:
                return accion
        return None
    
    def Render_Butts(self,surfs):
        for boton in self.botones:
            boton.Render_Butt(surfs)
