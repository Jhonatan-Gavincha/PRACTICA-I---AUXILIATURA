class Fruta:
    def __init__(self, nombre: str, tipo: str, vitaminas: list):
        self.nombre = nombre
        self.tipo = tipo
        self.v = vitaminas  
        self.nroVitaminas = len(vitaminas)
    def mostrar_info(self):
        """Muestra la información completa de la fruta"""
        vitaminas_str = " | ".join(self.v)
        return f"{self.nombre} ({self.tipo}): {self.nroVitaminas} vitaminas → {vitaminas_str}"   
    def obtener_vitaminas(self):
        """Retorna la lista de vitaminas"""
        return self.v
print("=== INSTANCIACIÓN DE FRUTAS ===")
fruta1 = Fruta("Kiwi", "Subtropical", ["K", "C", "E"])
vitaminas_naranja = ["C", "A", "B1", "B6"]
fruta2 = Fruta("Naranja", "Cítrica", vitaminas_naranja)
vitaminas_fresa = []
vitaminas_fresa.append("C")
vitaminas_fresa.append("B9")
vitaminas_fresa.append("K")
fruta3 = Fruta("Fresa", "Bosque", vitaminas_fresa)
frutas = [fruta1, fruta2, fruta3]
for fruta in frutas:
    print(fruta.mostrar_info())
print("\n=== FRUTA CON MÁS VITAMINAS ===")
fruta_mas_vitaminas = max(frutas, key=lambda fruta: fruta.nroVitaminas)
print(f"La fruta con más vitaminas es: {fruta_mas_vitaminas.mostrar_info()}")
print("\n=== VITAMINAS DE FRUTA ESPECÍFICA ===")
fruta_x = fruta2  
print(f"Vitaminas de {fruta_x.nombre}: {', '.join(fruta_x.obtener_vitaminas())}")
print("\n=== VITAMINAS DE FRUTAS CÍTRICAS ===")
frutas_citricas = [fruta for fruta in frutas if "cítrica" in fruta.tipo.lower()]
total_vitaminas_citricas = sum(fruta.nroVitaminas for fruta in frutas_citricas)
print(f"Frutas cítricas encontradas: {len(frutas_citricas)}")
for fruta in frutas_citricas:
    print(f"  - {fruta.nombre}: {fruta.nroVitaminas} vitaminas")
print(f"Total de vitaminas en frutas cítricas: {total_vitaminas_citricas}")
print("\n=== FRUTAS ORDENADAS POR VITAMINAS ===")
frutas_ordenadas = sorted(frutas, key=lambda fruta: fruta.v[0] if fruta.v else "")
print("Frutas ordenadas por su primera vitamina:")
for fruta in frutas_ordenadas:
    primera_vitamina = fruta.v[0] if fruta.v else "Sin vitaminas"
    print(f"  - {fruta.nombre}: primera vitamina = {primera_vitamina}")
print("\n=== FRUTAS ORDENADAS POR TODAS SUS VITAMINAS ===")
frutas_ordenadas_completo = sorted(frutas, key=lambda fruta: "".join(fruta.v))
for fruta in frutas_ordenadas_completo:
    print(f"  - {fruta.nombre}: vitaminas = {''.join(fruta.v)}")