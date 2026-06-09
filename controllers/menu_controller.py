from views.menu_view import MenuView
from models.socio import Socio, Abonado, NoSocio
from models.entrada import EntradaVIP, Tribuna, Palco

class MenuController:

    def __init__(self):
        self.personas = []
        self.entradas = []

    def iniciar(self):
        while True:
            opcion = MenuView.mostrar_menu()

            if opcion == "1":
                self.registrar_persona()
            elif opcion == "2":
                self.vender_entrada()
            elif opcion == "3":
                self.listar_personas()
            elif opcion == "4":
                self.listar_entradas()
            elif opcion == "0":
                print("Fin del sistema")
                break
            else:
                print("Opción inválida")

    def registrar_persona(self):
        nombre = input("Nombre: ")
        dni = input("DNI: ")
        edad = int(input("Edad: "))

        print("1.Socio 2.Abonado 3.No Socio")
        tipo = input("Tipo: ")

        if tipo == "1":
            obj = Socio(nombre, dni, edad, input("Número socio: "))
        elif tipo == "2":
            obj = Abonado(nombre, dni, edad, input("Número abono: "))
        else:
            obj = NoSocio(nombre, dni, edad, input("Número cuenta: "))

        self.personas.append(obj)
        print("Persona registrada")

    def vender_entrada(self):
        localizador = input("Localizador: ")
        precio = float(input("Precio: "))

        print("1.VIP 2.Tribuna 3.Palco")
        tipo = input("Tipo entrada: ")

        if tipo == "1":
            entrada = EntradaVIP(localizador, precio, input("Número VIP: "))
        elif tipo == "2":
            entrada = Tribuna(localizador, precio,
                              input("Fila: "), input("Grada: "))
        else:
            entrada = Palco(localizador, precio, input("Zona: "))

        self.entradas.append(entrada)
        print("Entrada registrada")

    def listar_personas(self):
        for p in self.personas:
            print(vars(p))

    def listar_entradas(self):
        for e in self.entradas:
            print(vars(e))