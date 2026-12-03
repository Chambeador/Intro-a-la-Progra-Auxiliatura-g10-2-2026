def sacarFactores(numero):
    lista = []
    for div in range(2, numero//2+1):
        if numero % div == 0:
            lista.append(div)
    return lista
    
    
    
def transformacion(lista):
    listaT = []
    for i in range(len(lista)):
        x = lista[i]
        factores = sacarFactores(x)
        #tenemos los factores
        if len(factores) != 0:
            for j in (factores):
                listaT.append(j)
            listaT.append(0)
    return listaT

