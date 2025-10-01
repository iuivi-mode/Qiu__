from VarMamis import *
from _7Upject import Soda_Pop,SodAnimation, CollKtablesS

class Grido:
    def __init__(self,resolu_XY,celda_tamano):
        
        self.filas = resolu_XY[1] // celda_tamano
        self.columnas = resolu_XY[0] // celda_tamano
        self.cell_tamano = celda_tamano
        # haz una lista de puros ceros 
        self.celdas = [[(0,0,0) for _ in range(self.columnas)] for _ in range(self.filas)]   

    def Dibujalo(self,pantalla):
        for fila in range(self.filas):
            for colu in range(self.columnas):
                color = VERDE_VALLE if self.celdas[fila][colu] else GRIS
                pygame.draw.rect(pantalla,color,
                                 (colu * self.cell_tamano,
                                  fila * self.cell_tamano,
                                  self.cell_tamano - 1,
                                  self.cell_tamano - 1))
    
    def Inicio_Rando(self):
        for fila in range(self.filas):
            for columna in range(self.columnas):
                if random.random() > 0.75: # 25% posibilidad de pared
                    textura_id = random.randint(1,5)
                    high__     = random.uniform(0.8,5.0)
                    pared_al_piso    = 0.0
                    self.celdas[fila][columna] = (textura_id,high__,pared_al_piso)
                else:       
                    # self.celdas[fila][columna]= random.choice([0,0,0,0,random.randint(1,5)])
                    self.celdas[fila][columna] = (0,0,0)

    def Limpiar(self):
        for fila in range(self.filas):
            for colum in range(self.columnas):
                self.celdas[fila][colum] =(0,0,0)
                
    def Click(self,filan,column):
        if 0 <= filan < self.filas and 0 <= column < self.columnas:
            textura_actual = self.celdas[filan][column][0]
            textura_siguie = (textura_actual + 1) % 6
            if textura_siguie == 0:
                self.celdas[filan][column] = (0, 0, 0)
            else:
                self.celdas[filan][column] = (textura_siguie, 1.0, 0.0)
      
class OverlayGrido:
    def __init__(self,juego, filas, columnas):
        self.juego = juego
        self.filas = filas
        self.columnas = columnas
        self.celdas = [["" for _ in range(self.columnas)] for _ in range(self.filas)]
        
        self.symbols = ["", "x", "o", "△"]
        self.symbol_colors = {
            "x": BLANCO_ALPHA,
            "o": (250, 90, 190),
            "△": (250, 250, 130)
        }

    def Dibujalo(self, superficie, font, celda_tamano):
        for fila in range(self.filas):
            for colu in range(self.columnas):
                rect = pygame.Rect(colu * celda_tamano, fila * celda_tamano, celda_tamano, celda_tamano)
                pygame.draw.rect(superficie, (75, 105, 0, 70), rect, 1)

                symbol = self.celdas[fila][colu]
                if symbol:
                    color = self.symbol_colors.get(symbol, (255, 255, 255))
                    text_surf = font.render(symbol, True, color)
                    text_rect = text_surf.get_rect(center=rect.center)
                    superficie.blit(text_surf, text_rect)

    def Click(self, filan, column,refreskera):
            if not (0 <= filan < self.filas and 0 <= column < self.columnas):
                return

            for i in range(len(refreskera.lista_refreskera) - 1, -1, -1):
                sprite = refreskera.lista_refreskera[i]
                if hasattr(sprite, 'grid_pos') and sprite.grid_pos == (filan, column):
                    refreskera.lista_refreskera.pop(i)
                    break

            current_symbol = self.celdas[filan][column]
            try:
                current_index = self.symbols.index(current_symbol)
            except ValueError:
                current_index = -1 
            next_index = (current_index + 1) % len(self.symbols)
            next_symbol = self.symbols[next_index]
            self.celdas[filan][column] = next_symbol

            # checar si la celda esta ocupada
            pos = (column + 0.5, filan + 0.5) 
            new_sprite = None
            
            if next_symbol == "o":
                new_sprite = CollKtablesS(self.juego, ubi='./Assets/texturas/7UPs/soda.png', pos=pos, escala=0.8)
            elif next_symbol == "△":
                info = ["An object placed from the editor.", "It seems important."]
                new_sprite = Soda_Pop(self.juego, ubi='./Assets/texturas/7UPs/trash.png',
                                      pos=pos, info_messages=info,
                                      escala=2.3, shifteo=0.2,
                                      colisionO_=DISTANCIA_POP)
            elif next_symbol == "x":
                new_sprite = SodAnimation(self.juego, ubi='./Assets/texturas/7UPs/animados/prueba/0.png', pos=pos, escala=2.2)
            
            # aniadir sprite nuevo
            if new_sprite:
                new_sprite.grid_pos = (filan, column) 
                refreskera.Dame_SpritE(new_sprite)     
                    
    def Limpiar(self):
        self.celdas=[["" for _ in range(self.columnas)] for _ in range(self.filas)]
    
    def Inicio_Rando(self):
        for f in range(self.filas):
          for c in range(self.columnas):
              self.celdas[f][c] = random.choice(["","","","",random.choice(["x","o","△"])])  
