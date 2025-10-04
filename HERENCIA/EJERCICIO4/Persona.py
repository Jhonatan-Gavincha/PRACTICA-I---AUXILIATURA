class Persona:
    def __init__(self, nombre, paterno, materno, edad):
        self.nombre = nombre
        self._paterno = paterno
        self._materno = materno
        self._edad = edad
    
    def mostrar(self):
        return f"{self.nombre} {self._paterno} {self._materno}, Edad: {self._edad}"

class Docente(Persona):
    def __init__(self, nombre, paterno, materno, edad, sueldo, regProfesional):
        super().__init__(nombre, paterno, materno, edad)
        self.sueldo = sueldo
        self.regProfesional = regProfesional
    
    def mostrar(self):
        base = super().mostrar()
        return f"Docente: {base}, Sueldo: ${self.sueldo}, Reg: {self.regProfesional}"

class Estudiante(Persona):
    def __init__(self, nombre, paterno, materno, edad, ru, matricula):
        super().__init__(nombre, paterno, materno, edad)
        self.ru = ru
        self.matricula = matricula
    
    def mostrar(self):
        base = super().mostrar()
        return f"Estudiante: {base}, RU: {self.ru}, Matrícula: {self.matricula}"
    
    def modificar_edad(self, nueva_edad):
        self._edad = nueva_edad
        print(f"Edad actualizada a: {nueva_edad}")

print("=== INSTANCIACIÓN ===")
estudiante1 = Estudiante("Ana", "García", "López", 20, "123456", "2023001")
estudiante2 = Estudiante("Carlos", "Martínez", "Silva", 22, "789012", "2023002")
docente1 = Docente("María", "Rodríguez", "Pérez", 35, 5000, "PROF-12345")
print("\n=== MOSTRAR INFORMACIÓN ===")
print(estudiante1.mostrar())
print(estudiante2.mostrar())
print(docente1.mostrar())
def promedio_edad(estudiantes):
    total = sum(est._edad for est in estudiantes)
    return total / len(estudiantes)

print(f"\nPromedio de edad de estudiantes: {promedio_edad([estudiante1, estudiante2])} años")
print("\n=== MODIFICAR EDAD ===")
estudiante1.modificar_edad(21)
print(estudiante1.mostrar())
print("\n=== COMPARAR EDADES ===")
print(f"¿Estudiante 1 tiene misma edad que docente? {estudiante1._edad == docente1._edad}")
print(f"¿Estudiante 2 tiene misma edad que docente? {estudiante2._edad == docente1._edad}")