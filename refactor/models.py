from pydantic import BaseModel, Field
from typing import List


class Producto(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    precio: float = Field(..., gt=0)
    cantidad: int = Field(..., ge=0)


class CarritoResponse(BaseModel):
    productos: List[Producto]
    total: float


class MensajeResponse(BaseModel):
    mensaje: str
    success: bool = True