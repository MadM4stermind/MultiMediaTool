# multimediatool/src/ui/windows.py
"""
Módulo de ventanas y diálogos de la interfaz gráfica
Define las ventanas principales y secundarias de la aplicación
"""

import tkinter as tk
import threading  # Centralizado aquí
from tkinter import ttk, filedialog, messagebox
from . import styles

class MainWindow:
    """Ventana principal de la aplicación"""
    
    def __init__(self, root: tk.Tk):
        """
        Inicializa la ventana principal
        """
        self.root = root
        self.root.title("MultiMediaTool")
        self.root.geometry("900x700")
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        self.create_menu_bar()
        self.create_main_area()
        self.create_status_bar()

    def create_menu_bar(self):
        """Crea la barra de menú"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Archivo", menu=file_menu)
        file_menu.add_command(label="Salir", command=self.root.quit)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ayuda", menu=help_menu)
        help_menu.add_command(label="Acerca de", command=self.show_about)

    def create_main_area(self):
        """Crea el área principal con pestañas"""
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Pestaña de imágenes
        self.images_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.images_tab, text="Imágenes")
        self.setup_images_tab()
        
        # Pestaña de videos
        self.videos_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.videos_tab, text="Videos")
        self.setup_videos_tab()

    def setup_images_tab(self):
        """Configura las herramientas de Cómics y Coleccionables"""
        frame_central = ttk.Frame(self.images_tab)
        frame_central.pack(expand=True)

        label = ttk.Label(
            frame_central, 
            text="Herramientas de Cómics (Límite 10MB)", 
            font=styles.FONTS['heading']
        )
        label.pack(pady=20)
        
        btn_pdf = ttk.Button(
            frame_central,
            text="Generar PDFs Equilibrados",
            command=lambda: self.ejecutar_accion_imagen("pdf")
        )
        btn_pdf.pack(pady=10, fill=tk.X)

        btn_cbz = ttk.Button(
            frame_central,
            text="Generar CBZ Coleccionable (Ligero)",
            command=lambda: self.ejecutar_accion_imagen("cbz")
        )
        btn_cbz.pack(pady=10, fill=tk.X)

    def setup_videos_tab(self):
        """Configura la pestaña de videos"""
        label = ttk.Label(self.videos_tab, text="Herramientas de Videos")
        label.pack(pady=20)
        
        btn = ttk.Button(
            self.videos_tab,
            text="Comprimir video",
            command=lambda: messagebox.showinfo("Info", "Función en desarrollo")
        )
        btn.pack(pady=10)

    def ejecutar_accion_imagen(self, tipo):
        """Maneja la selección de carpeta y lanza el hilo de procesamiento"""
        carpeta = filedialog.askdirectory(title="Selecciona la carpeta con las imágenes")
        if carpeta:
            self.status_var.set(f"Procesando {tipo.upper()}... por favor espera.")
            threading.Thread(
                target=self.hilo_procesamiento_imagen, 
                args=(carpeta, tipo), 
                daemon=True
            ).start()
            
    def hilo_procesamiento_imagen(self, carpeta, tipo):
        """Lógica de fondo que llama al core/images.py"""
        try:
            # Importación local para evitar problemas de dependencias al inicio
            from core.images import procesar_comic_con_wand, generar_cbz_equilibrado
            
            if tipo == "pdf":
                resultado = procesar_comic_con_wand(carpeta)
            else:
                resultado = generar_cbz_equilibrado(carpeta)
            
            self.root.after(0, lambda: self.mostrar_resultado("¡Éxito!", resultado))
        except Exception as e:
            error_msg = str(e)
            self.root.after(0, lambda: self.mostrar_resultado("Error", error_msg, True))
            
    def mostrar_resultado(self, titulo, mensaje, es_error=False):
        """Actualiza la UI con el resultado"""
        self.status_var.set("Listo")
        if es_error:
            messagebox.showerror(titulo, mensaje)
        else:
            messagebox.showinfo(titulo, f"Proceso completado:\n{mensaje}")

    def create_status_bar(self):
        """Crea la barra de estado"""
        self.status_var = tk.StringVar()
        self.status_var.set("Listo")
        
        status_bar = ttk.Label(
            self.root,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def show_about(self):
        """Muestra el diálogo Acerca de"""
        messagebox.showinfo(
            "Acerca de MultiMediaTool",
            "MultiMediaTool v1.0\n\nHerramienta de procesamiento multimedia\n\n"
            "Utilidades para optimizar cómics y gestionar medios."
        )