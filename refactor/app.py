from fastapi import FastAPI, HTTPException
from models import Producto, CarritoResponse, MensajeResponse
from services import carrito_service

app = FastAPI(title="API Carrito de Compras", version="1.0.0")


@app.get("/carrito", response_model=CarritoResponse)
def obtener_carrito():
    return CarritoResponse(
        productos=carrito_service.obtener_productos(),
        total=carrito_service.calcular_total()
    )


@app.post("/carrito/agregar", response_model=MensajeResponse)
def agregar_producto(producto: Producto):
    carrito_service.agregar_producto(producto.nombre, producto.precio, producto.cantidad)
    return MensajeResponse(mensaje=f"Producto '{producto.nombre}' agregado")


@app.delete("/carrito/eliminar/{nombre}", response_model=MensajeResponse)
def eliminar_producto(nombre: str):
    eliminado = carrito_service.eliminar_por_nombre(nombre)
    if eliminado:
        return MensajeResponse(mensaje=f"Producto '{nombre}' eliminado")
    raise HTTPException(status_code=404, detail=f"Producto '{nombre}' no encontrado")


@app.get("/carrito/total")
def obtener_total():
    return {"total": carrito_service.calcular_total()}


@app.delete("/carrito/vaciar", response_model=MensajeResponse)
def vaciar_carrito():
    carrito_service.vaciar()
    return MensajeResponse(mensaje="Carrito vaciado")


@app.get("/")
def root():
    return {"mensaje": "API Carrito de Compras - Librería"}