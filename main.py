import subprocess
import sys
import os
import importlib.util


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def verificar_instalacion(modulo):
    return importlib.util.find_spec(modulo) is not None


def instalar_dependencias(carpeta, mostrar_msg=True):
    if mostrar_msg:
        print(f"  -> Instalando dependencias de {carpeta}...")
    req_file = os.path.join(BASE_DIR, carpeta, "requirements.txt")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", req_file, "-q"])


def asegurar_dependencias():
    print("\n" + "="*50)
    print("  VERIFICANDO DEPENDENCIAS...")
    print("="*50)
    
    necesita_instalar = []
    
    if not verificar_instalacion("pytest"):
        necesita_instalar.append("pytest")
    if not verificar_instalacion("fastapi"):
        necesita_instalar.append("fastapi")
    if not verificar_instalacion("uvicorn"):
        necesita_instalar.append("uvicorn")
    
    if necesita_instalar:
        print(f"  * Instalando: {', '.join(necesita_instalar)}")
        subprocess.run([sys.executable, "-m", "pip", "install", 
                       "pytest", "fastapi", "uvicorn", "pydantic", "httpx", "-q"])
        print("  * Dependencias instaladas!\n")
    else:
        print("  * Todas las dependencias ya estan instaladas\n")


def ejecutar_fase_red():
    print("\n" + "="*50)
    print("  FASE RED - Ejecutando pruebas (deben fallar)")
    print("="*50 + "\n")
    
    if not verificar_instalacion("pytest"):
        instalar_dependencias("red")
    
    red_dir = os.path.join(BASE_DIR, "red")
    subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"], cwd=red_dir)


def ejecutar_fase_green():
    print("\n" + "="*50)
    print("  FASE GREEN - Ejecutando pruebas (deben pasar)")
    print("="*50 + "\n")
    
    if not verificar_instalacion("pytest"):
        instalar_dependencias("green")
    
    green_dir = os.path.join(BASE_DIR, "green")
    result = subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"], cwd=green_dir)
    if result.returncode == 0:
        print("\n" + "="*44)
        print("  * TODAS LAS PRUEBAS PASARON - PANTALLA VERDE")
        print("="*44)


def ejecutar_fase_refactor():
    print("\n" + "="*50)
    print("  FASE REFACTOR - Pruebas + API FastAPI")
    print("="*50 + "\n")
    
    print(">>> Ejecutando pruebas unitarias...\n")
    
    if not verificar_instalacion("pytest"):
        instalar_dependencias("refactor")
    
    refactor_dir = os.path.join(BASE_DIR, "refactor")
    subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"], cwd=refactor_dir)
    
    print("\n" + "-"*50)
    print(">>> Iniciando API FastAPI...")
    print(">>> Presiona Ctrl+C para detener\n")
    subprocess.run([sys.executable, "-m", "uvicorn", "app:app", "--reload"], cwd=refactor_dir)


def menu():
    asegurar_dependencias()
    
    while True:
        print("\n" + "="*50)
        print("  MENU TDD - Carrito de Compras (Libreria)")
        print("="*50)
        print("  [1] FASE RED      (pruebas sin codigo - ROJO)")
        print("  [2] FASE GREEN    (codigo minimo - VERDE)")
        print("  [3] FASE REFACTOR (FastAPI robusto)")
        print("  [4] Salir")
        print("-"*50)
        
        opcion = input("  Selecciona una opcion: ").strip()
        
        if opcion == "1":
            ejecutar_fase_red()
        elif opcion == "2":
            ejecutar_fase_green()
        elif opcion == "3":
            ejecutar_fase_refactor()
        elif opcion == "4":
            print("\nHasta luego!")
            break
        else:
            print("\n* Opcion invalida")


if __name__ == "__main__":
    menu()