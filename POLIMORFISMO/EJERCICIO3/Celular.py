class Celular:
    def __init__(self, nroTel, dueño, espacio, ram, nroApp):
        self.nroTel = nroTel
        self.dueño = dueño
        self.espacio = espacio
        self.ram = ram          
        self.nroApp = nroApp
    def mostrarDatos(self):
        print(f"Teléfono: {self.nroTel}")
        print(f"Dueño: {self.dueño}")
        print(f"Espacio: {self.espacio} GB")
        print(f"RAM: {self.ram} GB")
        print(f"Número de apps: {self.nroApp}")
        print("-"*30)
    def __add__(self, otro):
        if otro == "++":   
            self.nroApp += 10
        return self
    def __sub__(self, otro):
        if otro == "--":  
            self.espacio -= 5
            if self.espacio < 0:
                self.espacio = 0  
        return self
cel1 = Celular("78945612", "Jhonatan", 64, 8, 20)
print("=== Datos antes de los operadores ===")
cel1.mostrarDatos()
cel1 + "++"
cel1 - "--"
print("=== Datos después de los operadores ===")
cel1.mostrarDatos()
