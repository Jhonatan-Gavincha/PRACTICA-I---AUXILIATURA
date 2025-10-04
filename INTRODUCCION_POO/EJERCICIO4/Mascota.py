class Mascota:
    def __init__(self, nombre: str, tipo: str):
        self.nombre = nombre
        self.tipo = tipo
        self.energia = 50      
    def alimentar(self):
        """Aumenta la energía en 20 puntos, máximo 100"""
        self.energia += 20
        if self.energia > 100:
            self.energia = 100
        print(f"{self.nombre} ha sido alimentado. Energía actual: {self.energia}")
    def jugar(self):
        """Disminuye la energía en 15 puntos, mínimo 0"""
        self.energia -= 15
        if self.energia < 0:
            self.energia = 0
        print(f"{self.nombre} ha jugado. Energía actual: {self.energia}")
    def mostrar_estado(self):
        """Muestra el estado actual de la mascota"""
        return f"{self.nombre} ({self.tipo}): Energía = {self.energia}"
print("=== CREANDO MASCOTAS ===")
mascota1 = Mascota("Max", "Perro")
mascota2 = Mascota("Luna", "Gato")
print(mascota1.mostrar_estado())
print(mascota2.mostrar_estado())
print("\n=== ALIMENTANDO MASCOTAS ===")
mascota1.alimentar()
mascota2.alimentar()
print("\n=== JUGANDO CON MASCOTAS ===")
mascota1.jugar()
mascota2.jugar()
print("\n=== ALIMENTANDO NUEVAMENTE ===")
mascota1.alimentar()
mascota2.alimentar()
print("\n=== ESTADO FINAL ===")
print(mascota1.mostrar_estado())
print(mascota2.mostrar_estado())