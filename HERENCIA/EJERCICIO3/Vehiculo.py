class Vehiculo:
    def __init__(self, conductor, placa, id_vehiculo):
        self._conductor = conductor
        self._placa = placa
        self._id = id_vehiculo
    
    def mostrar_datos(self):
        return f"Placa: {self._placa}, Conductor: {self._conductor}"
    
    def cambiar_conductor(self, nuevo_conductor):
        self._conductor = nuevo_conductor
        print(f"Conductor cambiado a: {nuevo_conductor}")

class Bus(Vehiculo):
    def __init__(self, conductor, placa, id_vehiculo, capacidad, sindicato):
        super().__init__(conductor, placa, id_vehiculo)
        self.capacidad = capacidad
        self.sindicato = sindicato

class Auto(Vehiculo):
    def __init__(self, conductor, placa, id_vehiculo, caballos_fuerza, descapotable):
        super().__init__(conductor, placa, id_vehiculo)
        self.caballosFuerza = caballos_fuerza
        self.descapotable = descapotable

class Moto(Vehiculo):
    def __init__(self, conductor, placa, id_vehiculo, cilindrada, casco):
        super().__init__(conductor, placa, id_vehiculo)
        self.cilindrada = cilindrada
        self.casco = casco
print("=== INSTANCIANDO VEHÍCULOS ===")
bus1 = Bus("Juan Pérez", "ABC-123", 1, 50, "Sindicato A")
auto1 = Auto("María García", "XYZ-789", 2, 150, True)
moto1 = Moto("Carlos López", "DEF-456", 3, 250, True)
print("\n=== DATOS DE VEHÍCULOS ===")
print(f"Bus: {bus1.mostrar_datos()}")
print(f"Auto: {auto1.mostrar_datos()}")
print(f"Moto: {moto1.mostrar_datos()}")
print("\n=== CAMBIANDO CONDUCTOR ===")
bus1.cambiar_conductor("Pedro Rodríguez")
print(f"Bus después del cambio: {bus1.mostrar_datos()}")