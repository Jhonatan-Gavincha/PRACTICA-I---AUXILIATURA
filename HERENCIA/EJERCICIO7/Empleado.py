class Empleado:
    def __init__(self, nombre, sueldo_hora):
        self.nombre = nombre
        self.sueldoHora = sueldo_hora
    
    def sueldo_total(self):
        return self.sueldoHora * 160 

class Administrativo(Empleado):
    def __init__(self, nombre, sueldo_hora, cargo):
        super().__init__(nombre, sueldo_hora)
        self.cargo = cargo
    
    def sueldo_total(self):
        return super().sueldo_total()

class Chef(Empleado):
    def __init__(self, nombre, sueldo_hora, tipo, horas_extra):
        super().__init__(nombre, sueldo_hora)
        self.tipo = tipo
        self.horaExtra = horas_extra
    
    def sueldo_total(self):
        base = super().sueldo_total()
        extra = self.horaExtra * self.sueldoHora * 1.5  
        return base + extra

class Mesero(Empleado):
    def __init__(self, nombre, sueldo_hora, propina, horas_extra):
        super().__init__(nombre, sueldo_hora)
        self.propina = propina
        self.horaExtra = horas_extra
    def sueldo_total(self):
        base = super().sueldo_total()
        extra = self.horaExtra * self.sueldoHora * 1.5
        return base + extra + self.propina
print("=== INSTANCIACIÓN DE EMPLEADOS ===")
chef1 = Chef("Gordon Ramsay", 50, "Ejecutivo", 10)
mesero1 = Mesero("Ana García", 15, 200, 8)
mesero2 = Mesero("Carlos López", 15, 150, 5)
admin1 = Administrativo("María Rodríguez", 20, "Gerente")
admin2 = Administrativo("Pedro Martínez", 18, "Asistente")
empleados = [chef1, mesero1, mesero2, admin1, admin2]
print("\n=== LISTA DE EMPLEADOS ===")
for emp in empleados:
    tipo = emp.__class__.__name__
    print(f"{tipo}: {emp.nombre} - Sueldo total: ${emp.sueldo_total():.2f}")
print("\n=== EMPLEADOS CON SUELDO ESPECÍFICO ===")
sueldo_x = 3200  
print(f"Empleados con sueldo igual a ${sueldo_x}:")
for emp in empleados:
    if emp.sueldo_total() == sueldo_x:
        print(f"  - {emp.nombre}: ${emp.sueldo_total():.2f}")
print("\n=== DETALLE DE SUELDOS TOTALES ===")
for emp in empleados:
    base = emp.sueldoHora * 160
    if isinstance(emp, Chef):
        extra = emp.horaExtra * emp.sueldoHora * 1.5
        print(f"Chef {emp.nombre}: Base ${base:.2f} + Extra ${extra:.2f} = Total ${emp.sueldo_total():.2f}")
    elif isinstance(emp, Mesero):
        extra = emp.horaExtra * emp.sueldoHora * 1.5
        print(f"Mesero {emp.nombre}: Base ${base:.2f} + Extra ${extra:.2f} + Propina ${emp.propina} = Total ${emp.sueldo_total():.2f}")
    else:
        print(f"Administrativo {emp.nombre}: Base ${base:.2f} = Total ${emp.sueldo_total():.2f}")