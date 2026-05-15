# Pruebas TDD - Carrito de Compras (Librería)

Este proyecto implementa el ciclo TDD con 3 fases: RED, GREEN y REFACTOR.

## Requisitos a probar

1. **Eliminar productos del carrito** - Por nombre del producto
2. **Calcular el total del carrito** - Suma de (precio × cantidad) de cada producto
3. **Vaciar el carrito** - Eliminar todos los productos de una vez

## Estructura de carpetas

```
/red           -> Solo pruebas (deben fallar = ROJO)
/green         -> Código mínimo que pasa las pruebas (VERDE)
/refactor      -> Código robusto con FastAPI (REFACTOR)
/README_pruebas.md
/main.py       -> Menú para ejecutar cada fase
```

## Uso

Ejecutar el menú principal:

```bash
python main.py
```

Opciones disponibles:
- **[1] FASE RED** - Ejecutar pruebas (deben fallar, pantalla ROJA)
- **[2] FASE GREEN** - Ejecutar pruebas (deben pasar, pantalla VERDE)
- **[3] FASE REFACTOR** - Ejecutar pruebas + iniciar API
- **[4] Salir**

## Ejecutar cada fase manualmente

### FASE RED (pruebas sin código)
```bash
cd red
pip install -r requirements.txt
pytest -v
```
**Resultado esperado**: TODAS LAS PRUEBAS FALLAN (ROJO)

### FASE GREEN (código mínimo)
```bash
cd green
pip install -r requirements.txt
pytest -v
```
**Resultado esperado**: TODAS LAS PRUEBAS PASAN (VERDE)

### FASE REFACTOR (FastAPI robusto)
```bash
cd refactor
pip install -r requirements.txt
pytest -v                    # Pruebas unitarias
uvicorn app:app --reload     # Iniciar API en http://localhost:8000
```

## Endpoints API (FASE REFACTOR)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/carrito` | Ver carrito actual |
| POST | `/carrito/agregar` | Agregar producto |
| DELETE | `/carrito/eliminar/{nombre}` | Eliminar por nombre |
| GET | `/carrito/total` | Ver total |
| DELETE | `/carrito/vaciar` | Vaciar carrito |

## Captura de pantalla

Para tomar fotos del proceso:
1. Ejecutar **FASE RED** → Capturar pantalla ROJA (pruebas fallan)
2. Ejecutar **FASE GREEN** → Capturar pantalla VERDE (pruebas pasan)
3. Ejecutar **FASE REFACTOR** → Capturar pantalla VERDE + API funcionando