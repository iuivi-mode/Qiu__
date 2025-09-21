import pygame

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