class Persona:
    def __init__(self, nombre, apellido, ci):
        self.nombre = nombre
        self.apellido = apellido
        self.ci = ci    
    def mostrar(self):
        return f"{self.nombre} {self.apellido} - CI: {self.ci}"
class Cliente(Persona):
    def __init__(self, nombre, apellido, ci, idCliente, sucursal):
        super().__init__(nombre, apellido, ci)
        self.idCliente = idCliente
        self.sucursal = sucursal
    def comprar(self):
        return f"Cliente {self.idCliente} comprando en {self.sucursal}"
class Jefe(Persona):
    def __init__(self, nombre, apellido, ci, tipo, departamento):
        super().__init__(nombre, apellido, ci)
        self.tipo = tipo
        self.departamento = departamento
    def supervisar(self):
        return f"Jefe {self.tipo} supervisando {self.departamento}"
cliente1 = Cliente("Juan", "Pérez", "123456", "CLI001", "Centro")
jefe1 = Jefe("María", "Gómez", "789012", "Gerente", "Ventas")
print(cliente1.mostrar())
print(cliente1.comprar())
print(jefe1.mostrar())
print(jefe1.supervisar())