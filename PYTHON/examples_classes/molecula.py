import numpy as np

class Molecula:

    def __init__(self, simbolos, coordenadas):
        self.simbolos = simbolos
        self.coordenadas = coordenadas

    def numero_atomos(self):
        return len(self.simbolos)

    def formula(self):
        # contar cuantas veces aparece cada simbolo empleando un diccionario
        molformu = {}
        for symbol in self.simbolos:
            if symbol not in molformu: molformu[symbol]  = 1
            else                     : molformu[symbol] += 1
            
        # crear un string con la formula molecular
        string = ""
        for symbol, numero_de_veces in molformu.items():
            if numero_de_veces == 1: string += f"{symbol}"
            else                   : string += f"{symbol}{numero_de_veces}"
        return string


    def distancia(self, i, j):
        punto_i = np.array(self.coordenadas[i])
        punto_j = np.array(self.coordenadas[j])
        return np.linalg.norm(punto_i-punto_j)
        
        
        

agua = Molecula( ["O","H","H"] , [(0.0,0.0,0.0),(0.0,+0.76,-0.47),(0.0,-0.76,-0.47)] )

print("la formula del agua es:", agua.formula())

print("la distancia O--H es", agua.distancia(0,1),"Angstrom")
print("la distancia H--H es", agua.distancia(1,2),"Angstrom")


