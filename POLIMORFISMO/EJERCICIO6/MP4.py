class MP4:
    def __init__(self, marca, capacidad_gb):
        self.marca = marca
        self.capacidad_gb = capacidad_gb
        self.canciones = []  
        self.videos = []     
    def borrar(self, *args):
        if len(args) == 1:  
            for cancion in self.canciones[:]:
                if cancion[0] == args[0]:
                    self.canciones.remove(cancion)
                    return True
        elif len(args) == 2:  
            for cancion in self.canciones[:]:
                if cancion[0] == args[0] and cancion[1] == args[1]:
                    self.canciones.remove(cancion)
                    return True
        elif len(args) == 3:  
            for cancion in self.canciones[:]:
                if cancion[0] == args[0] and cancion[1] == args[1] and cancion[2] == args[2]:
                    self.canciones.remove(cancion)
                    return True
        return False
    def __add__(self, cancion):
        nombre, artista, peso = cancion
        for c in self.canciones:
            if c[0] == nombre and c[1] == artista:
                print("¡Ya existe esta canción!")
                return self
        espacio_ocupado = self._calcular_espacio()
        nuevo_espacio = espacio_ocupado + (peso / 1048576)  
        if nuevo_espacio > self.capacidad_gb:
            print("¡No hay espacio!")
            return self
        self.canciones.append([nombre, artista, peso])
        print("Canción añadida ")
        return self
    def __sub__(self, video):
        nombre, artista, peso = video
        for v in self.videos:
            if v[0] == nombre and v[1] == artista:
                print("¡Ya existe este video!")
                return self
        espacio_ocupado = self._calcular_espacio()
        nuevo_espacio = espacio_ocupado + (peso / 1024)  
        if nuevo_espacio > self.capacidad_gb:
            print("¡No hay espacio!")
            return self
        self.videos.append([nombre, artista, peso])
        print("Video añadido ")
        return self
    def _calcular_espacio(self):
        total = 0
        for cancion in self.canciones:
            total += cancion[2] / 1048576  
        for video in self.videos:
            total += video[2] / 1024  
        return total
    def capacidad_disponible(self):
        usado = self._calcular_espacio()
        disponible = self.capacidad_gb - usado
        print(f"Espacio usado: {usado:.2f}GB")
        print(f"Espacio libre: {disponible:.2f}GB")
        return disponible
    def mostrar(self):
        print(f"\nMP4 {self.marca}")
        print("Canciones:", len(self.canciones))
        for c in self.canciones:
            print(f"   {c[0]} - {c[1]} ({c[2]}KB)")     
        print("Videos:", len(self.videos))
        for v in self.videos:
            print(f"   {v[0]} - {v[1]} ({v[2]}MB)")
print("=== MP4 ===")
mp4 = MP4("Sony", 1.0) 
mp4 + ("Back To Black", "Amy Winehouse", 5000)
mp4 + ("Lost On You", "LP", 6000)
mp4 - ("Heathens", "twenty one pilots", 50)
mp4.mostrar()
mp4.capacidad_disponible()
mp4.borrar("Lost On You", "LP")
mp4.mostrar()