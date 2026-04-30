from .letras import siguienteLetra, letraAnterior
from openpyxl.worksheet.worksheet import Worksheet
from .errores import *
import openpyxl as xl

MAX_COL = "ZZ"
MIN_COL = "A"
MAX_FIL = 1048576
MIN_FIL = 1


class Indices:
    __col:str
    __fil:int

    def __init__(self, col:str = "A", fil:int = 1):
        """CLASE Indices:
        
        param:
            -   col: **str** un solo caracter, letra mayuscula
            -   fil: **int** positivo estricto

        errores:
            -   **TypeError**: si col no es **str** o fil no es **int**
            -   **ErrorIndiceNegativo**: si el fil ingresado es cero o negativo
            -   **ErrorIndicePalabra**: si el col no es un string alfabetico de hasta 3 palabras
            -   **ErrorCaracterExtranio**: si el col es un caracter no alfabetico (no es una letra)


        Crea un indice de Excel dado una letra y un numero. 
        """
        
        if ((type(col) != str) or (type(fil) != int)): raise TypeError("La columna debe ser un caracter y la fila un numero")
        if (fil < 0): raise ErrorIndiceNegativo("El indice debe ser mayor o igual que")
        if (len(col) > 2): raise ErrorIndicePalabra("El indice debe ser un string alfabetico de hasta 2 letras") 
        if (not col.isalpha()): raise ErrorCaracterExtranio("El indice debe ser un caracter de letra")

        self.__col = col.upper()
        self.__fil = fil
        
    def indice(self):
        self.__verificarIndice()
        return self.__col + f"{self.__fil}"

    def nextCol(self):
        self.__verificarIndice()
        match len(self.__col):
            case 1:
                if self.__col == "Z":
                    self.__col = "AA"
                else:
                    self.__col = siguienteLetra(self.__col)
            case 2:
                if self.__col == MAX_COL:
                    raise ErrorColumnaMaxima("Se alcanzó el maximo de columnas posible")
                elif self.__col[1] == "Z":
                    self.__col = siguienteLetra(self.__col[0]) + "A"
                else:
                    self.__col = self.__col[0] + siguienteLetra(self.__col[1])

    def prevCol(self):
        self.__verificarIndice()
        match len(self.__col):
            case 1:
                if self.__col != MIN_COL:
                    self.__col = letraAnterior(self.__col)
                else:
                    raise ErrorFilaMinima("Se alcanzó el minimo de columnas posibles")
            case 2: 
                if self.__col == "AA":
                    self.__col = "Z"
                elif self.__col[1] == "A":
                    self.__col = letraAnterior(self.__col[0]) + "A"
                else:
                    self.__col = self.__col[0] + letraAnterior(self.__col[1])

    def nextFil(self):
        self.__verificarIndice()
        if self.__fil < MAX_FIL:
            self.__fil += 1
        else:
            raise ErrorFilaMaxima("Se alcanzó el máximo de filas posibles")

    def prevFil(self):
        self.__verificarIndice()
        if self.__fil > MAX_COL:
            self.__fil -= 1
        else:
            raise ErrorFilaMinima("Se calcanzó el máximo de filas posibles")
    
    def copiar(self):
        self.__verificarIndice()
        return Indices(self.__col,self.__fil)
    
    def volverCol(self):
        self.__col = MIN_COL

    def volverFil(self):
        self.__fil = MIN_FIL

    def __verificarIndice(self):
        """
        -   errores:
            -   **ErrorIndiceNegativo**: si el fil ingresado es cero o negativo
            -   **ErrorIndicePalabra**: si el col no es un string alfabetico de hasta 3 palabras
            -   **ErrorCaracterExtranio**: si el col es un caracter no alfabetico (no es una letra)

        Verifica constantemente los atributos previamente mencionados esten bien colocados    
        """
        if (not self.__col.isalpha()): raise ErrorCaracterExtranio("El indice debe ser un caracter de letra")
        if (len(self.__col) > 2): raise ErrorIndicePalabra("El indice debe ser de un solo caracter") 
        if (self.__fil < 1): raise ErrorIndiceNegativo("El indice debe ser estrictamente un numero positivo")
