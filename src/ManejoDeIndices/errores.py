class ErrorColumnaMinima(RuntimeError):
    def  __init__(self, *args):
        super().__init__(*args)

class ErrorColumnaMaxima(RuntimeError):
    def __init__(self, *args):
        super().__init__(*args)

class ErrorFilaMinima(RuntimeError):
    def __init__(self, *args):
        super().__init__(*args)

class ErrorFilaMaxima(RuntimeError):
    def __init__(self, *args):
        super().__init__(*args)

class ErrorIndiceNegativo(RuntimeError):
    def __init__(self, *args):
        super().__init__(*args)

class ErrorIndicePalabra(RuntimeError):
    def __init__(self, *args):
        super().__init__(*args)

class ErrorCaracterExtranio(RuntimeError):
    def __init__(self, *args):
        super().__init__(*args)

class ErrorIteracionNegativa(RuntimeError):
    def __init__(self, *args):
        super().__init__(*args)

