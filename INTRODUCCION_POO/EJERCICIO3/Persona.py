class Persona:
    def __init__(self, nombre, paterno, materno, edad, ci):
        self.nombre = nombre
        self.paterno = paterno
        self.materno = materno
        self.edad = edad
        self.ci = ci
    def mostrarDatos(self):
        print(f"Nombre completo: {self.nombre} {self.paterno} {self.materno}")
        print(f"Edad: {self.edad}")
        print(f"CI: {self.ci}")
    def mayorDeEdad(self):
        if self.edad >= 18:
            print(f"{self.nombre} es mayor de edad.")
            return True
        else:
            print(f"{self.nombre} es menor de edad.")
            return False
    def modificarEdad(self, nueva_edad):
        if nueva_edad > 0:
            self.edad = nueva_edad
            print(f"Edad actualizada a {self.edad} años.")
        else:
            print("La edad no puede ser negativa.")
persona1 = Persona("Carlos", "García", "López", 22, "1234567")
persona2 = Persona("María", "García", "Pérez", 17, "7654321")
print("=== Datos de Persona 1 ===")
persona1.mostrarDatos()
print("\n=== Datos de Persona 2 ===")
persona2.mostrarDatos()
print("\n--- Verificación de mayoría de edad ---")
persona1.mayorDeEdad()
persona2.mayorDeEdad()
print("\n--- Modificando edad de María ---")
persona2.modificarEdad(19)
print("\n--- Comparando apellidos paternos ---")
if persona1.paterno == persona2.paterno:
    print("Ambas personas tienen el mismo apellido paterno.")
else:
    print("Las personas tienen apellidos paternos diferentes.")
