import os
import re
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox

def natural_sort_key(s):
    return [int(text) if text.isdigit() else text.lower()
            for text in re.split('([0-9]+)', s)]

def seleccionar_carpeta():
    # Crea una ventana oculta de tkinter
    root = tk.Tk()
    root.withdraw() 
    # Abre el explorador de archivos
    carpeta = filedialog.askdirectory(title="Selecciona la carpeta con tus imágenes")
    root.destroy()
    return carpeta

def procesar_con_magick(carpeta_origen, limite_mb=9.7):
    if not carpeta_origen:
        return

    extensiones = ('.jpg', '.jpeg', '.png', '.bmp', '.webp')
    archivos = [f for f in os.listdir(carpeta_origen) if f.lower().endswith(extensiones)]
    archivos.sort(key=natural_sort_key)

    if not archivos:
        messagebox.showwarning("Sin imágenes", "No se encontraron imágenes compatibles.")
        return

    nombre_base = os.path.basename(os.path.normpath(carpeta_origen))
    os.makedirs("temp_webp", exist_ok=True)
    
    grupo_actual = []
    peso_acumulado = 0
    parte = 1

    try:
        for nombre in archivos:
            ruta_in = os.path.join(carpeta_origen, nombre)
            ruta_out = os.path.join("temp_webp", f"{os.path.splitext(nombre)[0]}.webp")

            # Conversión WebP optimizada
            subprocess.run(['magick', ruta_in, '-quality', '75', '-define', 'webp:method=6', ruta_out], check=True)
            
            peso_archivo = os.path.getsize(ruta_out) / (1024 * 1024)
            
            if peso_acumulado + peso_archivo > limite_mb:
                generar_pdf(grupo_actual, f"{nombre_base}_Parte{parte}.pdf")
                parte += 1
                grupo_actual = []
                peso_acumulado = 0
            
            grupo_actual.append(ruta_out)
            peso_acumulado += peso_archivo

        if grupo_actual:
            generar_pdf(grupo_actual, f"{nombre_base}_Parte{parte}.pdf")
            
        messagebox.showinfo("Éxito", f"Proceso completado. Se crearon {parte} partes.")

    finally:
        # Limpieza de temporales
        if os.path.exists("temp_webp"):
            for f in os.listdir("temp_webp"):
                os.remove(os.path.join("temp_webp", f))
            os.rmdir("temp_webp")

def generar_pdf(lista_rutas, nombre_salida):
    comando = ['magick'] + lista_rutas + [nombre_salida]
    subprocess.run(comando, check=True)

if __name__ == "__main__":
    folder = seleccionar_carpeta()
    if folder:
        procesar_con_magick(folder)