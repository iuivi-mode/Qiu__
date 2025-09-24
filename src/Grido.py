from VarMamis import *

class Grido:
    def __init__(self,resolu_XY,celda_tamano):
        
        self.filas = resolu_XY[1] // celda_tamano
        self.columnas = resolu_XY[0] // celda_tamano
        self.cell_tamano = celda_tamano
        # haz una lista de puros ceros 
        self.celdas = [[0 for _ in range(self.columnas)] for _ in range(self.filas)]
        

    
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
                self.celdas[fila][columna]= random.choice([0,0,0,0,random.randint(1,5)])
                
    def Limpiar(self):
        for fila in range(self.filas):
            for colum in range(self.columnas):
                self.celdas[fila][colum] = 0
                
    def Click(self,filan,column):
        if 0 <= filan < self.filas and 0 <= column < self.columnas:
            # self.celdas[filan][column] = not self.celdas[filan][column] # solo activar 
            self.celdas[filan][column] = (self.celdas[filan][column] + 1) % 6 # recorrer texturas con cada click
            
    