import random
class KillaMaskaq:
    def __init__(self):
        self.__registro = []
    
    def generarRegistro(self, tamano):
        self.__registro = []
        movimientos = ['v', '>', '<', '^']
        for i in range(tamano):
            indice = random.randint(0,3)
            self.__registro.append(movimientos[indice])
        
