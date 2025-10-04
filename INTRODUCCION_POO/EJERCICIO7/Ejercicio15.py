class Carta:
    def __init__(self, codigo, remitente, destinatario, descripcion):
        self.codigo = codigo
        self.remitente = remitente
        self.destinatario = destinatario
        self.descripcion = descripcion
class Buzon:
    def __init__(self, numero):
        self.numero = numero
        self.cartas = []
    def agregar_carta(self, carta):
        self.cartas.append(carta)    
    def mostrar_cartas(self):
        print(f"\nBuzón {self.numero}:")
        for carta in self.cartas:
            print(f"  - {carta.codigo}: De {carta.remitente} para {carta.destinatario}")
carta1 = Carta("C123", "Juan Álvarez", "Peter Chaves", "Hola Peter, te extraño mucho")
carta2 = Carta("C456", "Pepe Mujica", "Wilmer Pérez", "Querido Wilmer, te amo con todo mi corazón")
carta3 = Carta("C789", "Paty Vasques", "Pepe Mujica", "Hola Pepe, espero que estés bien")
carta4 = Carta("C101", "Maria Lopez", "Peter Chaves", "El amor verdadero existe")
carta5 = Carta("C102", "Carlos Ruiz", "Wilmer Pérez", "Amor y paz para todos")
carta6 = Carta("C103", "Ana Garcia", "Juan Álvarez", "Te quiero mucho mi amor")
buzon1 = Buzon(1)
buzon1.agregar_carta(carta1)
buzon1.agregar_carta(carta2)
buzon2 = Buzon(2)
buzon2.agregar_carta(carta3)
buzon2.agregar_carta(carta4)
buzon3 = Buzon(3)
buzon3.agregar_carta(carta5)
buzon3.agregar_carta(carta6)
buzon1.mostrar_cartas()
buzon2.mostrar_cartas()
buzon3.mostrar_cartas()
print("\n=== CARTAS DE PETER CHAVES ===")
todos_buzones = [buzon1, buzon2, buzon3]
contador = 0
for buzon in todos_buzones:
    for carta in buzon.cartas:
        if carta.destinatario == "Peter Chaves":
            contador += 1
            print(f"  - {carta.codigo} de {carta.remitente}")
print(f"Peter Chaves recibió {contador} cartas")
print("\n=== ELIMINAR CARTA C456 ===")
for buzon in todos_buzones:
    for carta in buzon.cartas[:]:  
        if carta.codigo == "C456":
            buzon.cartas.remove(carta)
            print("Carta C456 eliminada")
print("\n=== REMITENTES QUE RECIBIERON ===")
for buzon in todos_buzones:
    for carta in buzon.cartas:
        remitente = carta.remitente
        for otro_buzon in todos_buzones:
            for otra_carta in otro_buzon.cartas:
                if otra_carta.destinatario == remitente:
                    print(f"  - {remitente} recibió carta de {otra_carta.remitente}")
print("\n=== BUSCAR PALABRA 'AMOR' ===")
for buzon in todos_buzones:
    for carta in buzon.cartas:
        if "amor" in carta.descripcion.lower():
            print(f"  - Código: {carta.codigo}")
            print(f"    De: {carta.remitente}")
            print(f"    Para: {carta.destinatario}")
            print(f"    Texto: {carta.descripcion}")