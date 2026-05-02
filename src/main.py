#multimedia_tool/src/ui/main.py
"""
MultiMediaTool - Herramienta de procesamiento multimedia
Punto de entrada principal de la aplicación con GUI de Tkinter
"""

import tkinter as tk
from ui.windows import MainWindow

def main():
    # 1. Crear la raíz de la aplicación
    root = tk.Tk()
    
    # 2. Configurar el ícono y aspectos globales si fuera necesario
    # root.iconbitmap('assets/icon.ico') # Si tienes un ícono
    
    # 3. Inicializar la interfaz principal pasando el root
    app = MainWindow(root)
    
    # 4. Iniciar el bucle de eventos
    root.mainloop()

if __name__ == "__main__":
    main()