from .errores import ErrorIndicePalabra, ErrorCaracterExtranio

ABECEDARIO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LETRAS = 26
NO_ENCONTRADO = -1

def buscarLetra(letra:str, letraInicial:int = 0, letraFinal:int = LETRAS-1) -> int:
    __verificarLetra(letra)    
    if (ABECEDARIO[letraFinal] < letra) or (ABECEDARIO[letraInicial] > letra):
        return NO_ENCONTRADO

    mit = (letraFinal + letraInicial) // 2

    if ABECEDARIO[mit] == letra:
        return mit
    
    if ABECEDARIO[mit] < letra:
        return buscarLetra(letra,mit +1, letraFinal)
    
    return buscarLetra(letra, letraInicial, mit-1)

def siguienteLetra(letra:str) -> str:
    __verificarLetra(letra)
    pos = buscarLetra(letra.upper())
    
    if pos == LETRAS - 1:
        return ABECEDARIO[0]

    return ABECEDARIO[pos + 1]

def letraAnterior(letra:str):
    __verificarLetra(letra)
    pos = buscarLetra(letra.upper())
    if pos == 0:
        return ABECEDARIO[LETRAS -1]

    return ABECEDARIO[pos - 1]

def recorrerLetras(letraInicial:str,letraFinal:str):
    __verificarLetra(letraInicial)
    __verificarLetra(letraFinal)
    inicio = ABECEDARIO.index(letraInicial.upper())
    fin = ABECEDARIO.index(letraFinal.upper())+1
    for i in range(inicio,fin):
        yield ABECEDARIO[i]
    
    
def __verificarLetra(letra:str):
    if type(letra) != str: raise TypeError("Ingrese un string de un caracter letra")
    if len(letra) >1: raise ErrorIndicePalabra("Ingrese una string de letra de un caracter")
    if not letra.isalpha(): raise ErrorCaracterExtranio("Ingrese un caracter que sea letra")

