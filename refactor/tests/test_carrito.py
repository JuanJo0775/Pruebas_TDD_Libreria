import pytest
from services import CarritoService


class TestCarritoService:
    def setup_method(self):
        self.carrito = CarritoService()

    def test_agregar_producto(self):
        self.carrito.agregar_producto("Libro", 10000, 2)
        assert len(self.carrito.productos) == 1

    def test_eliminar_producto_por_nombre(self):
        self.carrito.agregar_producto("Libro", 10000, 2)
        self.carrito.agregar_producto("Cuaderno", 5000, 1)
        self.carrito.eliminar_por_nombre("Libro")
        assert len(self.carrito.productos) == 1
        assert self.carrito.productos[0].nombre == "Cuaderno"

    def test_eliminar_producto_no_existe(self):
        self.carrito.agregar_producto("Libro", 10000, 2)
        self.carrito.eliminar_por_nombre("NoExiste")
        assert len(self.carrito.productos) == 1

    def test_calcular_total_carrito(self):
        self.carrito.agregar_producto("Libro", 10000, 2)
        self.carrito.agregar_producto("Cuaderno", 5000, 3)
        total = self.carrito.calcular_total()
        assert total == 35000

    def test_calcular_total_vacio(self):
        total = self.carrito.calcular_total()
        assert total == 0

    def test_vaciar_carrito(self):
        self.carrito.agregar_producto("Libro", 10000, 2)
        self.carrito.agregar_producto("Cuaderno", 5000, 1)
        self.carrito.vaciar()
        assert len(self.carrito.productos) == 0

    def test_vaciar_carrito_vacio(self):
        self.carrito.vaciar()
        assert len(self.carrito.productos) == 0

    def test_productos_con_cantidad_cero(self):
        self.carrito.agregar_producto("Libro", 10000, 0)
        total = self.carrito.calcular_total()
        assert total == 0

    def test_eliminar_producto_case_insensitive(self):
        self.carrito.agregar_producto("Libro", 10000, 2)
        self.carrito.eliminar_por_nombre("LIBRO")
        assert len(self.carrito.productos) == 0