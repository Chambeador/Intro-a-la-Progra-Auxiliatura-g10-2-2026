class Qatiq:
    def __init__(self, valle):
        self.__valle = valle
        
    def rastrearKM(self, registro):
        respuesta = (-1, -1)
        #donde lo buscamos
        #en el valle
        valleBusqueda = self.__valle.getValle()
        n = len(valleBusqueda)
        #hacemos una busqueda en la matriz
        #vamos posicion por posicion y si es igual a la primera
        #del registro hacemos la busqueda
        for fila in range(n):
            for col in range(n):
                if valleBusqueda[fila][col] == registro[0]:
                    #vale la pena hacer la busqueda
                    x = fila
                    y = col
                    bandera = True
                    for mov in registro:
                        if valleBusqueda[x][y] != mov:
                            #secuendia de pasos no es la
                            #de KM
                            bandera = False
                        else:
                            if mov == '>':
                                y += 1
                            elif mov == 'v':
                                x += 1
                            elif mov == '<':
                                y -= 1
                            else:
                                x -= 1
                            if x < 0 or y < 0 or x >= n or y >= n:
                                bandera = False
                    if bandera == True:
                        #encontramos al KM
                        respuesta = (x,y)
        return respuesta                        
                    
                    
                    
                    
         
