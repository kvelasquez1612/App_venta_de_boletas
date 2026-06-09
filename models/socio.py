from models.persona import Persona

class Socio(Persona):
    def __init__(self, nombre, dni, edad, num_socio):
        super().__init__(nombre, dni, edad)
        self.num_socio = num_socio

class Abonado(Persona):
    def __init__(self, nombre, dni, edad, num_abono):
        super().__init__(nombre, dni, edad)
        self.num_abono = num_abono

class NoSocio(Persona):
    def __init__(self, nombre, dni, edad, num_cuenta):
        super().__init__(nombre, dni, edad)
        self.num_cuenta = num_cuenta