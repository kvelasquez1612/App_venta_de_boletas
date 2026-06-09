class MenuView:

    @staticmethod
    def mostrar_menu():
        print("\n=== SISTEMA VENTA DE BOLETAS ===")
        print("1. Registrar persona")
        print("2. Vender entrada")
        print("3. Listar personas")
        print("4. Listar entradas")
        print("0. Salir")
        return input("Seleccione una opción: ")