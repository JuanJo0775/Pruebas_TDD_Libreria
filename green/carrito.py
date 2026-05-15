class Carrito:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, nombre, precio, cantidad):
        self.productos.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})

    def eliminar_por_nombre(self, nombre):
        self.productos = [p for p in self.productos if p["nombre"] != nombre]

    def calcular_total(self):
        return sum(p["precio"] * p["cantidad"] for p in self.productos)

    def vaciar(self):
        self.productos = []