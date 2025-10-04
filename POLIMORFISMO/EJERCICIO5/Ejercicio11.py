class Pasajero:
    def __init__(self, nombre="", edad=0, genero="", nroHabitacion=0, costoPasaje=0.0):
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        self.nroHabitacion = nroHabitacion
        self.costoPasaje = costoPasaje
    def __pos__(self):
        print("=== INGRESAR DATOS DEL PASAJERO ===")
        self.nombre = input("Nombre: ")
        self.edad = int(input("Edad: "))
        self.genero = input("Género (M/F): ")
        self.nroHabitacion = int(input("Número de habitación: "))
        self.costoPasaje = float(input("Costo del pasaje: "))
        return self    
    def __neg__(self):
        print(f"PASAJERO: {self.nombre}, Edad: {self.edad}, Género: {self.genero}")
        print(f"Habitación: {self.nroHabitacion}, Costo: ${self.costoPasaje}")
        return self
class Crucero:
    def __init__(self, nombre="", paisOrigen="", paisDestino="", nroPasajeros=0):
        self.nombre = nombre
        self.paisOrigen = paisOrigen
        self.paisDestino = paisDestino
        self.nroPasajeros = nroPasajeros
        self.pasajeros = [[None] * 100 for _ in range(3)]  
        self.totalPasajeros = 0
    def __pos__(self):
        print("=== INGRESAR DATOS DEL CRUCERO ===")
        self.nombre = input("Nombre del crucero: ")
        self.paisOrigen = input("País origen: ")
        self.paisDestino = input("País destino: ")
        self.nroPasajeros = int(input("Número máximo de pasajeros: "))
        return self
    def __neg__(self):
        print(f"\n=== CRUCERO: {self.nombre} ===")
        print(f"Origen: {self.paisOrigen} -> Destino: {self.paisDestino}")
        print(f"Pasajeros registrados: {self.totalPasajeros}")
        
        if self.totalPasajeros > 0:
            print("\nLISTA DE PASAJEROS:")
            for i in range(self.totalPasajeros):
                nombre = self.pasajeros[0][i] if self.pasajeros[0][i] else "Sin nombre"
                habitacion = self.pasajeros[1][i] if self.pasajeros[1][i] else 0
                costo = self.pasajeros[2][i] if self.pasajeros[2][i] else 0
                print(f"  {i+1}. {nombre} - Hab: {habitacion} - ${costo}")
        return self
    def agregar_pasajero(self, pasajero):
        """Agrega un pasajero al crucero"""
        if self.totalPasajeros < 100:
            self.pasajeros[0][self.totalPasajeros] = pasajero.nombre
            self.pasajeros[1][self.totalPasajeros] = pasajero.nroHabitacion
            self.pasajeros[2][self.totalPasajeros] = pasajero.costoPasaje
            self.totalPasajeros += 1
        else:
            print("No hay capacidad para más pasajeros")
    def __eq__(self, other):
        if isinstance(other, Crucero):
            total_self = sum(filter(None, self.pasajeros[2][:self.totalPasajeros]))
            total_other = sum(filter(None, other.pasajeros[2][:other.totalPasajeros]))
            return total_self == total_other
        return False
    def suma_costos(self):
        """Calcula la suma total de costos"""
        return sum(filter(None, self.pasajeros[2][:self.totalPasajeros]))    
    def __add__(self, other):
        if isinstance(other, Crucero):
            return self.totalPasajeros == other.totalPasajeros
        return False    
    def __sub__(self, other):
        if isinstance(other, Crucero):
            hombres_self = self.totalPasajeros // 2  
            mujeres_self = self.totalPasajeros - hombres_self
            
            hombres_other = other.totalPasajeros // 2  
            mujeres_other = other.totalPasajeros - hombres_other
            return {
                'crucero1': {'hombres': hombres_self, 'mujeres': mujeres_self},
                'crucero2': {'hombres': hombres_other, 'mujeres': mujeres_other}
            }
        return None
print("=== INSTANCIACIÓN ===")
crucero1 = Crucero("Ocean Dream", "España", "Italia", 200)
crucero2 = Crucero("Caribbean Princess", "USA", "México", 150)
pasajero1 = Pasajero("Juan Vargas", 35, "M", 502, 500)
pasajero2 = Pasajero("Martina Vasques", 28, "F", 603, 1000)
pasajero3 = Pasajero("Wilmer Montero", 42, "M", 401, 925)
pasajero4 = Pasajero("Ana López", 31, "F", 305, 750)
pasajero5 = Pasajero("Carlos Ruiz", 45, "M", 208, 850)
crucero1.agregar_pasajero(pasajero1)
crucero1.agregar_pasajero(pasajero2)
crucero1.agregar_pasajero(pasajero3)
crucero2.agregar_pasajero(pasajero4)
crucero2.agregar_pasajero(pasajero5)
print("\n=== MOSTRAR INFORMACIÓN ===")
-crucero1
-crucero2
print("\n=== COMPARAR SUMA DE COSTOS ===")
total1 = crucero1.suma_costos()
total2 = crucero2.suma_costos()
print(f"Crucero 1 - Total costos: ${total1}")
print(f"Crucero 2 - Total costos: ${total2}")
print(f"¿Tienen el mismo total de costos? {crucero1 == crucero2}")
print("\n=== COMPARAR CANTIDAD DE PASAJEROS ===")
print(f"Crucero 1 - Pasajeros: {crucero1.totalPasajeros}")
print(f"Crucero 2 - Pasajeros: {crucero2.totalPasajeros}")
print(f"¿Tienen la misma cantidad de pasajeros? {crucero1 + crucero2}")
print("\n=== DISTRIBUCIÓN POR GÉNERO ===")
distribucion = crucero1 - crucero2
if distribucion:
    print("Crucero 1:")
    print(f"  Hombres: {distribucion['crucero1']['hombres']}")
    print(f"  Mujeres: {distribucion['crucero1']['mujeres']}")
    print("Crucero 2:")
    print(f"  Hombres: {distribucion['crucero2']['hombres']}")
    print(f"  Mujeres: {distribucion['crucero2']['mujeres']}")