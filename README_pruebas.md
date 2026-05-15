# Pruebas TDD - Carrito de Compras (Libreria)

Este proyecto implementa el ciclo TDD con 3 fases: RED, GREEN y REFACTOR.

## Requisitos probados

1. **Eliminar productos del carrito** - Por nombre del producto
2. **Calcular el total del carrito** - Suma de (precio x cantidad) de cada producto
3. **Vaciar el carrito** - Eliminar todos los productos de una vez

## Estructura

```
/red           -> Solo pruebas (deben fallar = ROJO)
/green         -> Codigo minimo que pasa las pruebas (VERDE)
/refactor      -> Codigo robusto con FastAPI (REFACTOR)
main.py        -> Menu para ejecutar cada fase
README_pruebas.md
```

## Uso - EL PROFE SOLO EJECUTA ESTO

```bash
python main.py
```

El programa automaticamente:
1. Verifica si las dependenciasestan instaladas
2. Si no estan, las instala (pytest, fastapi, uvicorn, etc.)
3. Muestra el menu para seleccionar la fase

## Opciones del menu

- **[1] FASE RED** - Ejecutar pruebas (deben fallar, pantalla ROJA)
- **[2] FASE GREEN** - Ejecutar pruebas (deben pasar, pantalla VERDE)
- **[3] FASE REFACTOR** - Ejecutar pruebas + iniciar API
- **[4] Salir**

## Para tomar fotos

1. Ejecutar **FASE RED** -> Capturar pantalla ROJA
2. Ejecutar **FASE GREEN** -> Capturar pantalla VERDE
3. Ejecutar **FASE REFACTOR** -> Capturar pantalla VERDE + API

## Endpoints API (solo en FASE REFACTOR)

| Metodo | Endpoint |
|--------|----------|
| GET | `/` |
| GET | `/carrito` |
| POST | `/carrito/agregar` |
| DELETE | `/carrito/eliminar/{nombre}` |
| GET | `/carrito/total` |
| DELETE | `/carrito/vaciar` |
| GET | `/health` |

Acceder a documentacion interactiva: http://localhost:8000/docs