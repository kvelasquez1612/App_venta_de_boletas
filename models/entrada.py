class Entrada:
    def __init__(self, localizador, precio):
        self.localizador = localizador
        self.precio = precio

class EntradaVIP(Entrada):
    def __init__(self, localizador, precio, numero_vip):
        super().__init__(localizador, precio)
        self.numero_vip = numero_vip

class Tribuna(Entrada):
    def __init__(self, localizador, precio, fila, grada):
        super().__init__(localizador, precio)
        self.fila = fila
        self.grada = grada

class Palco(Entrada):
    def __init__(self, localizador, precio, zona):
        super().__init__(localizador, precio)
        self.zona = zona