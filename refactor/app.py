from fastapi import FastAPI, HTTPException
from models import Producto, CarritoResponse, MensajeResponse
from services import CarritoService
from typing import Dict

app = FastAPI(
    title="API Carrito de Compras - Librería",
    version="1.0.0",
    description="API para gestión de carrito de compras con pruebas TDD"
)

carrito: CarritoService = CarritoService()


@app.get("/", tags=["Root"])
def root() -> Dict[str, str]:
    return {
        "mensaje": "API Carrito de Compras - Librería",
        "documentación": "/docs",
        "estado": "activo"
    }


@app.get("/carrito", response_model=CarritoResponse, tags=["Carrito"])
def obtener_carrito() -> CarritoResponse:
    productos = carrito.obtener_productos()
    total = carrito.calcular_total()
    return CarritoResponse(productos=productos, total=total)


@app.post(
    "/carrito/agregar",
    response_model=MensajeResponse,
    status_code=201,
    tags=["Carrito"]
)
def agregar_producto(producto: Producto) -> MensajeResponse:
    if not producto.nombre or not producto.nombre.strip():
        raise HTTPException(status_code=400, detail="El nombre del producto no puede estar vacío")
    
    if producto.precio <= 0:
        raise HTTPException(status_code=400, detail="El precio debe ser mayor a 0")
    
    if producto.cantidad < 0:
        raise HTTPException(status_code=400, detail="La cantidad no puede ser negativa")
    
    carrito.agregar_producto(
        nombre=producto.nombre.strip(),
        precio=producto.precio,
        cantidad=producto.cantidad
    )
    
    return MensajeResponse(
        mensaje=f"Producto '{producto.nombre}' agregado al carrito",
        success=True
    )


@app.delete(
    "/carrito/eliminar/{nombre}",
    response_model=MensajeResponse,
    tags=["Carrito"]
)
def eliminar_producto(nombre: str) -> MensajeResponse:
    if not nombre or not nombre.strip():
        raise HTTPException(status_code=400, detail="El nombre no puede estar vacío")
    
    eliminado = carrito.eliminar_por_nombre(nombre.strip())
    
    if eliminado:
        return MensajeResponse(
            mensaje=f"Producto '{nombre}' eliminado del carrito",
            success=True
        )
    
    raise HTTPException(
        status_code=404,
        detail=f"Producto '{nombre}' no encontrado en el carrito"
    )


@app.get("/carrito/total", tags=["Carrito"])
def obtener_total() -> Dict[str, float]:
    return {
        "total": carrito.calcular_total(),
        "cantidad_productos": len(carrito.obtener_productos())
    }


@app.delete(
    "/carrito/vaciar",
    response_model=MensajeResponse,
    tags=["Carrito"]
)
def vaciar_carrito() -> MensajeResponse:
    cantidad = len(carrito.obtener_productos())
    carrito.vaciar()
    
    return MensajeResponse(
        mensaje=f"Carrito vaciado. Se eliminaron {cantidad} productos",
        success=True
    )


@app.get("/health", tags=["Sistema"])
def health_check() -> Dict[str, str]:
    return {"status": "healthy", "servicio": "carrito-api"}