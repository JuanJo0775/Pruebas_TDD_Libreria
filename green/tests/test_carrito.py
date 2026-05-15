import pytest


class TestCarrito:
    def test_agregar_producto(self):
        from carrito import Carrito
        carrito = Carrito()
        carrito.agregar_producto("Libro", 10000, 2)
        assert len(carrito.productos) == 1

    def test_eliminar_producto_por_nombre(self):
        from carrito import Carrito
        carrito = Carrito()
        carrito.agregar_producto("Libro", 10000, 2)
        carrito.agregar_producto("Cuaderno", 5000, 1)
        carrito.eliminar_por_nombre("Libro")
        assert len(carrito.productos) == 1
        assert carrito.productos[0]["nombre"] == "Cuaderno"

    def test_eliminar_producto_no_existe(self):
        from carrito import Carrito
        carrito = Carrito()
        carrito.agregar_producto("Libro", 10000, 2)
        carrito.eliminar_por_nombre("NoExiste")
        assert len(carrito.productos) == 1

    def test_calcular_total_carrito(self):
        from carrito import Carrito
        carrito = Carrito()
        carrito.agregar_producto("Libro", 10000, 2)
        carrito.agregar_producto("Cuaderno", 5000, 3)
        total = carrito.calcular_total()
        assert total == 35000

    def test_calcular_total_vacio(self):
        from carrito import Carrito
        carrito = Carrito()
        total = carrito.calcular_total()
        assert total == 0

    def test_vaciar_carrito(self):
        from carrito import Carrito
        carrito = Carrito()
        carrito.agregar_producto("Libro", 10000, 2)
        carrito.agregar_producto("Cuaderno", 5000, 1)
        carrito.vaciar()
        assert len(carrito.productos) == 0

    def test_vaciar_carrito_vacio(self):
        from carrito import Carrito
        carrito = Carrito()
        carrito.vaciar()
        assert len(carrito.productos) == 0

    def test_productos_con_cantidad_cero(self):
        from carrito import Carrito
        carrito = Carrito()
        carrito.agregar_producto("Libro", 10000, 0)
        total = carrito.calcular_total()
        assert total == 0