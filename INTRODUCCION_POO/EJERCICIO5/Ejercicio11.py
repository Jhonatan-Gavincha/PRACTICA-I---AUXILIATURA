class Producto:
    def __init__(self, nombre, precio):
        self.__nombre = nombre      
        self.__precio = precio
    def get_nombre(self):
        return self.__nombre
    def get_precio(self):
        return self.__precio
    def set_nombre(self, nombre):
        self.__nombre = nombre
    def set_precio(self, precio):
        self.__precio = precio
    def mostrar_info(self):
        print(f"Producto: {self.__nombre}, Precio: Bs. {self.__precio:.2f}")
    def __del__(self):
        print(f"Objeto Producto '{self.__nombre}' eliminado.")
class Pedido:
    def __init__(self, id_pedido, estado):
        self.__id_pedido = id_pedido
        self.__estado = estado
    def get_id_pedido(self):
        return self.__id_pedido
    def get_estado(self):
        return self.__estado
    def set_id_pedido(self, id_pedido):
        self.__id_pedido = id_pedido
    def set_estado(self, estado):
        self.__estado = estado
    def mostrar_info(self):
        print(f"Pedido N°{self.__id_pedido} - Estado: {self.__estado}")
    def __del__(self):
        print(f"Objeto Pedido N°{self.__id_pedido} eliminado.")
producto1 = Producto("Café Latte", 15.50)
pedido1 = Pedido(101, "Preparando")
print("=== Información del producto ===")
producto1.mostrar_info()
print("\n=== Información del pedido ===")
pedido1.mostrar_info()
