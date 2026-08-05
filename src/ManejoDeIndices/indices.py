from .letras import siguienteLetra, letraAnterior
from openpyxl.worksheet.worksheet import Worksheet
from .errores import *
import openpyxl as xl

class Indice:
    #CONSTANTES
    __MAX_COL = "ZZZ"
    __MIN_COL = "A"
    __MAX_FIL = 1048576
    __MIN_FIL = 1

    #ATRIBUTOS
    __col:str
    __fil:int

    #CONSTRUCTOR
    def __init__(self, col:str = "A", fil:int = 1):
        """CLASE Indice:
        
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

        self.__verificarIndice(col,fil)

        self.setCol(col.upper())
        self.setFil(fil)
        
    #GENERAL
    def __repr__(self):
        return "Indice "+self.indice()

    #METODOS DE CLASE
    def indice(self) -> str:
        """Retorna un string con la direccion del indice
        
        RETURN:
            **str** direccion en el excel del indice"""
        return self.__col + f"{self.__fil}"

    def nextCol(self, iteraciones:int = 1):
        """Mueve el indice a la siguiente columna
        
        PARAMETROS:
            -   iteraciones **int**: por defecto 1. Mayor e igual que 1
        
        EXCEPCIONES:
            -   **ErrorColumnaMaxima**: si ya estamos en la columna maxima (ZZZ)
            -   **TypeError**: si el parametro iteraciones no es int
            -   **ErrorIteracionNegativa**: si el parametro itercaciones es 0 o negativo
            """
        if (self.getCol() == self.__MAX_COL): raise ErrorColumnaMaxima("Se alcanzó el maximo de columnas posibles")
        self.__verificarIteraciones(iteraciones)

        if iteraciones > 1:
            self.nextCol(iteraciones-1)
        self.setCol(self.__sumarUnoLetra(self.getCol()))

    def prevCol(self, iteraciones:int = 1):
        """Mueve el indice a la columna anterior
        
        PARAMETROS:
            -   iteraciones **int**: por defecto 1. Mayor e igual que 1
        
        EXCEPCIONES:
            -   **ErrorColumnaMinima**: si ya estamos en la columna maxima (A)
            -   **TypeError**: si el parametro iteraciones no es int
            -   **ErrorIteracionNegativa**: si el parametro itercaciones es 0 o negativo
            """
        if (self.getCol() == self.__MIN_COL):
            raise ErrorColumnaMinima("Se alcanzó el minimo de columnas posibles")
        self.__verificarIteraciones(iteraciones)

        if (iteraciones > 1):
            self.prevCol(iteraciones-1)
        self.setCol(self.__restarUnoLetra(self.getCol()))

    def nextFil(self, iteraciones:int = 1):
        """Mueve el indice a la siguiente fila
        
        PARAMETROS:
            -   iteraciones **int**: por defecto 1. Mayor e igual que 1
        
        EXCEPCIONES:
            -   **ErrorFilaMaxima**: si ya estamos en la fila maxima (1048576)
            -   **TypeError**: si el parametro iteraciones no es int
            -   **ErrorIteracionNegativa**: si el parametro itercaciones es 0 o negativo
            """
        if self.getFil() == self.__MAX_FIL: raise ErrorFilaMaxima("Se alcanzó el máximo de filas posibles")
        self.__verificarIteraciones(iteraciones)
        self.setFil(self.getFil()+iteraciones)

    def prevFil(self,iteraciones:int = 1):
        """Mueve el indice a la fila anterior
        
        PARAMETROS:
            -   iteraciones **int**: por defecto 1. Mayor e igual que 1
        
        EXCEPCIONES:
            -   **ErrorFilaMinima**: si ya estamos en la fila minima (1)
            -   **TypeError**: si el parametro iteraciones no es int
            -   **ErrorIteracionNegativa**: si el parametro itercaciones es 0 o negativo
            """
        if self.getFil() == self.__MAX_FIL: raise ErrorFilaMinima("Se alcanzó el minimo de filas posibles")
        self.__verificarIteraciones(iteraciones)
        self.setFil(self.getFil()-iteraciones)
    
    def copiar(self):
        """Crea una copia exacta del indice
        
        RETURN:
            **Indice**: una copia del indice en la misma direccion
            
        """
        return Indice(self.__col,self.__fil)
    
    def volverCol(self):
        """Coloca al indice en la columna A"""
        self.setCol(self.__MIN_COL)

    def volverFil(self):
        """Coloca al indice en la fila 1"""
        self.setFil(self.__MIN_FIL)

    def celdaVacia(self,hoja:Worksheet) -> bool:
        return Indice.leerValorDeCelda(hoja, self) == None

    #METODOS INTERNOS
    def __sumarUnoLetra(self, columna:str):
        """Dada una palabra, mueve una letra a la siguiente poscicion, 
        como si de sumar 1 a la letra estuvieramos hablando.
        ejemplos: A + 1 = B. T + 1 = U.  Z+1 = AA, CAPAZ + 1 = CAPBA
        
        
        """
        if columna[-1] == 'Z' : 
            if len(columna) == 1:
                return 'A'+siguienteLetra(columna)
            return self.__sumarUnoLetra(columna[:-1])+siguienteLetra(columna[-1])
        return columna[:-1]+siguienteLetra(columna[-1])
    
    def __restarUnoLetra(self, columna:str):
        if columna[-1] == 'A': 
            if (len(columna) == 2) and (columna[0] == 'A'):
                return letraAnterior(columna[-1])
            return self.__restarUnoLetra(columna[:-1])+letraAnterior(columna[-1])
        return columna[:-1]+letraAnterior(columna[-1])



    #VERIFICACIONES
    @staticmethod
    def __verificarIteraciones(iteraciones:int):
        if type(iteraciones) is not int:
            raise TypeError("Ingresa un tipo int para las iteraciones")
        if (iteraciones < 1):
            raise ErrorIteracionNegativa("Ingrese un numero positivo de iteraciones")

    @staticmethod
    def __verificarColumna(letra:str):
        if type(letra) is not str:
            raise TypeError("El indice de columna debe ser string")
        if (len(letra) > 3):
            raise ErrorIndicePalabra("El indice debe tener cuanto mucho 3 letras")
        if (not letra.isalpha()):
            raise ErrorCaracterExtranio("El indice debe contener unicamente caracteres alfabeticos")
    
    @staticmethod
    def __verificarFila(numero:int):
        if type(numero) != int:
            raise TypeError("La fila debe ser un numero int")
        if numero <= 0:
            raise ErrorIndiceNegativo("El numero del indice debe ser mayor que 1")

    def __verificarIndice(self,col,fil):
        """
        -   errores:
            -   **ErrorIndiceNegativo**: si el fil ingresado es cero o negativo
            -   **ErrorIndicePalabra**: si el col no es un string alfabetico de hasta 3 palabras
            -   **ErrorCaracterExtranio**: si el col es un caracter no alfabetico (no es una letra)

        Verifica constantemente los atributos previamente mencionados esten bien colocados    
        """
        self.__verificarColumna(col)
        self.__verificarFila(fil)
        

    #METODOS ESTATICOS

    @staticmethod
    def moverColumnaIndice(*indices:tuple, iteraciones:int = 1):
        indice:Indice
        
        for indice in indices:
            indice.nextCol(iteraciones)

    def volverColumnaIndice(*indice):
        for indice in indice:
            indice.prevCol()

    def moverFilaIndice(*indice):
        for indice in indice:
            indice.nextFil()

    def volverColumnaIndice(*indice):
        for indice in indice:
            indice.prevFil()

    @staticmethod
    def leerValorDeCelda(hoja:Worksheet,indice) -> int|str|float|bool:
        return hoja[indice.indice()].value
    
    @staticmethod
    def editarValorCelda(hoja:Worksheet,indice,valor:int|str|float|bool):
        hoja[indice.indice()].value = valor

    #GENERADORES
    @staticmethod
    def recorrerColumna(columna:str, fila:int, iteraciones: int): 
        Indice.__verificarIteraciones(iteraciones)
        indice = Indice(columna, fila)

        for i in range(iteraciones):
            if i > 0:
                indice.nextFil()
            yield indice

    @staticmethod
    def recorrerFila(fila:int,columna:str,iteraciones:int):
        Indice.__verificarIteraciones(iteraciones)
        indice = Indice(columna,fila)

        for i in range(iteraciones):
            if i > 0:
                indice.nextCol()
            yield indice

    #GETTERS
    def getFil(self):
        return self.__fil
    
    def getCol(self):
        return self.__col
    
    #SETTERS
    def setFil(self, fil:int):
        self.__verificarFila(fil)
        self.__fil = fil

    def setCol(self, col:str):
        self.__verificarColumna(col)
        self.__col = col
