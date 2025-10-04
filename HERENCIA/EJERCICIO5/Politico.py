class Politico:
    def __init__(self, profesion, añosExp):
        self.profesion = profesion
        self.añosExp = añosExp

class Partido:
    def __init__(self, nombreP, rol):
        self.nombreP = nombreP
        self.rol = rol

class Presidente(Politico, Partido):
    def __init__(self, nombre, apellido, profesion, añosExp, nombreP, rol):
        Politico.__init__(self, profesion, añosExp)
        Partido.__init__(self, nombreP, rol)
        self.nombre = nombre
        self.apellido = apellido

    def mostrarInfo(self):
        print(f"Nombre: {self.nombre} {self.apellido}")
        print(f"Profesión: {self.profesion}, Años de experiencia: {self.añosExp}")
        print(f"Partido: {self.nombreP}, Rol en el partido: {self.rol}")
        print("-"*40)
p1 = Presidente("Juan", "Pérez", "Abogado", 15, "Partido A", "Líder")
p2 = Presidente("Ana", "Gómez", "", 0, "", "")
p2.profesion = "Economista"
p2.añosExp = 12
p2.nombreP = "Partido B"
p2.rol = "Secretaria"
p2.nombre = "Ana"
p2.apellido = "Gómez"
presidentes = [
    p1,
    p2,
    Presidente("Luis", "Martínez", "Ingeniero", 10, "Partido C", "Vocal")
]
nombre_buscar = "Ana"
print(f"=== Buscando al presidente de nombre '{nombre_buscar}' ===")
for pres in presidentes:
    if pres.nombre == nombre_buscar:
        print(f"Partido: {pres.nombreP}, Profesión: {pres.profesion}")
