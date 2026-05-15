import subprocess
import sys
import os


def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


def ejecutar_fase_red():
    print("\n" + "="*50)
    print("  FASE RED - Ejecutando pruebas (deben fallar)")
    print("="*50 + "\n")
    subprocess.run([sys.executable, "-m", "pytest", "-v"], cwd="red")


def ejecutar_fase_green():
    print("\n" + "="*50)
    print("  FASE GREEN - Ejecutando pruebas (deben pasar)")
    print("="*50 + "\n")
    result = subprocess.run([sys.executable, "-m", "pytest", "-v"], cwd="green")
    if result.returncode == 0:
        print("\n✓ TODAS LAS PRUEBAS PASARON - PANTALLA VERDE")


def ejecutar_fase_refactor():
    print("\n" + "="*50)
    print("  FASE REFACTOR - Pruebas + API FastAPI")
    print("="*50 + "\n")
    
    print(">>> Ejecutando pruebas unitarias...\n")
    subprocess.run([sys.executable, "-m", "pytest", "-v"], cwd="refactor")
    
    print("\n" + "-"*50)
    print(">>> Iniciando API FastAPI...")
    print(">>> Presiona Ctrl+C para detener\n")
    subprocess.run([sys.executable, "-m", "uvicorn", "app:app", "--reload"], cwd="refactor")


def menu():
    while True:
        print("\n" + "="*50)
        print("  MENÚ TDD - Carrito de Compras (Librería)")
        print("="*50)
        print("  [1] FASE RED      (pruebas sin código - ROJO)")
        print("  [2] FASE GREEN    (código mínimo - VERDE)")
        print("  [3] FASE REFACTOR (FastAPI robusto)")
        print("  [4] Salir")
        print("-"*50)
        
        opcion = input("  Selecciona una opción: ").strip()
        
        if opcion == "1":
            limpiar_pantalla()
            ejecutar_fase_red()
        elif opcion == "2":
            limpiar_pantalla()
            ejecutar_fase_green()
        elif opcion == "3":
            limpiar_pantalla()
            ejecutar_fase_refactor()
        elif opcion == "4":
            print("\n¡Hasta luego!")
            break
        else:
            print("\n⚠ Opción inválida")


if __name__ == "__main__":
    menu()