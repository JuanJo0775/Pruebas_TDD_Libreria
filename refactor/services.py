from models import Producto


class CarritoService:
    def __init__(self):
        self.productos: list[Producto] = []

    def agregar_producto(self, nombre: str, precio: float, cantidad: int) -> None:
        producto = Producto(nombre=nombre, precio=precio, cantidad=cantidad)
        self.productos.append(producto)

    def eliminar_por_nombre(self, nombre: str) -> bool:
        antes = len(self.productos)
        self.productos = [p for p in self.productos if p.nombre.lower() != nombre.lower()]
        return len(self.productos) < antes

    def calcular_total(self) -> float:
        return sum(p.precio * p.cantidad for p in self.productos)

    def vaciar(self) -> None:
        self.productos = []

    def obtener_productos(self) -> list[Producto]:
        return self.productos


carrito_service = CarritoService()