import os
import sys
import subprocess
import webbrowser
from time import sleep

def main():
    # Verificar se o backend está instalado
    backend_dir = os.path.join(os.path.dirname(__file__), "backend")
    requirements_file = os.path.join(backend_dir, "requirements.txt")
    
    print("Instalando dependências do backend...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_file])
    
    # Iniciar o servidor backend
    print("Iniciando servidor backend...")
    backend_process = subprocess.Popen([
        sys.executable, "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000", "--reload"
    ], cwd=backend_dir)
    
    # Aguardar o servidor iniciar
    sleep(3)
    
    # Abrir o frontend no navegador
    frontend_file = os.path.join(os.path.dirname(__file__), "frontend", "index.html")
    webbrowser.open(f"file://{frontend_file}")
    
    print("Sistema iniciado! O frontend deve abrir automaticamente no navegador.")
    print("Pressione Ctrl+C para encerrar o sistema.")
    
    try:
        backend_process.wait()
    except KeyboardInterrupt:
        print("Encerrando sistema...")
        backend_process.terminate()

if __name__ == "__main__":
    main()