class Ordenador:
    def __init__(self, codigo, numero, ram, procesador, estado):
        self.codigo = codigo
        self.numero = numero
        self.ram = ram
        self.procesador = procesador
        self.estado = estado 
    def mostrar(self):
        print(f"Código: {self.codigo}, Número: {self.numero}, RAM: {self.ram}GB, "
              f"Procesador: {self.procesador}, Estado: {self.estado}")
class Laboratorio:
    def __init__(self, nombre, capacidad):
        self.nombre = nombre
        self.capacidad = capacidad
        self.ordenadores = [] 
    def informacion(self, criterio=None):
        print(f"=== Laboratorio: {self.nombre} ===")
        for ord in self.ordenadores:
            if criterio is None:
                ord.mostrar()
            elif criterio == "activo" or criterio == "inactivo":
                if ord.estado == criterio:
                    ord.mostrar()
            elif criterio == "ram":
                if ord.ram > 8:
                    ord.mostrar()
            elif isinstance(criterio, Laboratorio):
                if ord in criterio.ordenadores:
                    ord.mostrar()
        print("-"*50)
    def agregar_ordenador(self, ordenador):
        if len(self.ordenadores) < self.capacidad:
            self.ordenadores.append(ordenador)
        else:
            print("No hay espacio en el laboratorio.")
    def trasladar_ordenadores(self, otros_lab, cantidad):
        if cantidad > len(self.ordenadores):
            cantidad = len(self.ordenadores)
        print(f"\n--- Traslado de {cantidad} ordenadores de {self.nombre} a {otros_lab.nombre} ---")
        print("Antes del traslado:")
        print(f"{self.nombre}: {[o.codigo for o in self.ordenadores]}")
        print(f"{otros_lab.nombre}: {[o.codigo for o in otros_lab.ordenadores]}")
        for _ in range(cantidad):
            ordenador = self.ordenadores.pop(0)  
            otros_lab.agregar_ordenador(ordenador)  
        print("Después del traslado:")
        print(f"{self.nombre}: {[o.codigo for o in self.ordenadores]}")
        print(f"{otros_lab.nombre}: {[o.codigo for o in otros_lab.ordenadores]}")
lab1 = Laboratorio("Lasin 1", 5)
lab2 = Laboratorio("Lasin 2", 5)
o1 = Ordenador("A101", 1, 8, "Intel i5", "activo")
o2 = Ordenador("A102", 2, 16, "Intel i7", "activo")
o3 = Ordenador("A103", 3, 4, "Intel i3", "inactivo")
o4 = Ordenador("B201", 1, 12, "AMD Ryzen 5", "activo")
o5 = Ordenador("B202", 2, 8, "Intel i5", "inactivo")
o6 = Ordenador("B203", 3, 16, "Intel i9", "activo")
lab1.agregar_ordenador(o1)
lab1.agregar_ordenador(o2)
lab1.agregar_ordenador(o3)
lab2.agregar_ordenador(o4)
lab2.agregar_ordenador(o5)
lab2.agregar_ordenador(o6)
print("\n--- Ordenadores activos en lab1 ---")
lab1.informacion("activo")
print("\n--- Ordenadores con RAM > 8GB en lab2 ---")
lab2.informacion("ram")
lab1.trasladar_ordenadores(lab2, 2)
