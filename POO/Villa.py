import random
class Valle:
    def __init__(self, n):
        self.__n = n
        self.__valle = []
    
    def getValle(self):
        return self.__valle
    
    def generarEspacio(self):
        self.__valle = []
        movimientos = ['v', '>', '<', '^']
        for fila in range(self.__n):
            filaGenerada = []
            for col in range(self.__n):
                indice = random.randint(0,3)
                filaGenerada.append(movimientos[indice])
            self.__valle.append(filaGenerada)
        
                
                
    
