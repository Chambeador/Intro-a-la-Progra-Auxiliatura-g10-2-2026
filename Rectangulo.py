class Rectangulo:
    def __init__(self, base, altura):
        self.__base = base
        self.__altura = altura
        self.__familia = 2*(base+altura)
        self.__rango = base*altura
        self.__casta = getCasta()
        
    def getCasta(self):
        casta = "Cuadrado"
        if self.__altura > self.__base:
            casta = "Altisimo"
        elif self.__base > self.__altura:
            casta = "Basilungo"
        return casta
    
    def getFamilia(self):
        return self.__familia
    
    def getRango(self):
        return self.__rango
    
    def evolucionar(self):
        if self.getCasta() != "Cuadrado":
            #puede evoluacionar        
            mayor = max(base, altura)
            menor = min(base, altura)
            if self.__base%2 == 0 and self.__altura%2 == 0:
                #ambos son pares
                cociente = mayor % menor
                if self.__base > self.__altura:
                    self.__base -= cociente
                    self.__altura += cociente
                else:
                    self.__altura -= cociente
                    self.__base += cociente    
            else:
                #hay uno como minimo impar 
                cociente = (self.__base+self.__altura)%menor
                if self.__base > self.__altura:
                    self.__base -= cociente
                    self.__altura += cociente
                else:
                    self.__altura -= cociente
                    self.__base += cociente
            #aqui termina de evolucionar el rectangulo
            #tiene nueva familia y tiene nueva casta y tiene nuevo rango
                    
               
            
