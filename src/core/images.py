#multimediatool/src/core/images.py
"""
Módulo de procesamiento de imágenes usando Pillow
Funciones para convertir, redimensionar y generar PDFs equilibrados
"""
import os
import re
import math
import zipfile
from io import BytesIO
from PIL import Image
from .utils import natural_sort_key

def natural_sort_key(s):
    """Ordena cadenas con números de forma lógica (1, 2, 10...)"""
    return [int(text) if text.isdigit() else text.lower() 
            for text in re.split('([0-9]+)', s)]

def obtener_nombre_base(carpeta_origen, archivos):
    """Genera un nombre para el PDF basado en la carpeta o el primer archivo"""
    if not archivos:
        return "comic_final"
    nombre_carpeta = os.path.basename(os.path.normpath(carpeta_origen))
    return nombre_carpeta if nombre_carpeta else "comic_final"

def procesar_comic_con_wand(carpeta_origen, limite_paginas=45):
    """
    Genera PDFs con una repartición de páginas equilibrada para evitar
    archivos finales con muy pocas páginas.
    """
    extensiones = ('.jpg', '.jpeg', '.png', '.webp', '.bmp')
    archivos = [f for f in os.listdir(carpeta_origen) if f.lower().endswith(extensiones)]
    archivos.sort(key=natural_sort_key)

    if not archivos:
        return "No se encontraron imágenes."

    nombre_base = obtener_nombre_base(carpeta_origen, archivos)
    total = len(archivos)
    
    # --- LÓGICA DE EQUILIBRIO ---
    # 1. Calculamos cuántas partes necesitamos en total
    num_partes = math.ceil(total / limite_paginas)
    # 2. Dividimos el total entre el número de partes para saber cuántas van en cada una
    paginas_por_parte = math.ceil(total / num_partes)
    
    resultados = []
    ANCHO_ESTANDAR = 1200
    CALIDAD = 75 



    def generar_pdf_pillow(lista_nombres, nombre_salida):
        imagenes_listas = []
        for nombre in lista_nombres:
            ruta = os.path.join(carpeta_origen, nombre)
            try:
                img = Image.open(ruta).convert('RGB')
                w_percent = (ANCHO_ESTANDAR / float(img.size[0]))
                h_size = int((float(img.size[1]) * float(w_percent)))
                img_res = img.resize((ANCHO_ESTANDAR, h_size), Image.Resampling.LANCZOS)
                imagenes_listas.append(img_res)
            except Exception as e:
                print(f"Error en {nombre}: {e}")
        
        if imagenes_listas:
            ruta_pdf = os.path.join(carpeta_origen, nombre_salida)
            imagenes_listas[0].save(
                ruta_pdf, 
                save_all=True, 
                append_images=imagenes_listas[1:], 
                optimize=True,
                quality=CALIDAD,
                format="PDF"
            )
            peso = os.path.getsize(ruta_pdf) / (1024 * 1024)
            return f"{nombre_salida} ({len(lista_nombres)} págs) - {peso:.2f} MB"
        return None

    # Iteramos según la nueva distribución equilibrada
    for i in range(num_partes):
        inicio = i * paginas_por_parte
        fin = min(inicio + paginas_por_parte, total)
        grupo = archivos[inicio:fin]
        
        if not grupo:
            continue
            
        nombre_archivo = f"{nombre_base}_Parte{i+1}.pdf"
        res = generar_pdf_pillow(grupo, nombre_archivo)
        if res:
            resultados.append(res)

    return "Proceso equilibrado completado:\n" + "\n".join(resultados)


def generar_cbz_equilibrado(carpeta_origen, limite_paginas=45):
    """Crea archivos CBZ optimizados para Discord (<10MB)."""
    extensiones = ('.jpg', '.jpeg', '.png', '.webp', '.bmp')
    archivos = [f for f in os.listdir(carpeta_origen) if f.lower().endswith(extensiones)]
    archivos.sort(key=natural_sort_key)

    if not archivos:
        raise Exception("No se encontraron imágenes en la carpeta.")

    total = len(archivos)
    nombre_base = os.path.basename(carpeta_origen)
    num_partes = math.ceil(total / limite_paginas)
    pags_por_parte = math.ceil(total / num_partes)
    
    resultados = []
    ANCHO_MAX = 1200 

    for i in range(num_partes):
        inicio = i * pags_por_parte
        fin = min(inicio + pags_por_parte, total)
        grupo = archivos[inicio:fin]
        
        nombre_cbz = f"{nombre_base}_Parte{i+1}.cbz"
        ruta_cbz = os.path.join(carpeta_origen, nombre_cbz)
        
        with zipfile.ZipFile(ruta_cbz, 'w') as cbz:
            for archivo in grupo:
                ruta_img = os.path.join(carpeta_origen, archivo)
                with Image.open(ruta_img) as img:
                    img = img.convert('RGB')
                    if img.width > ANCHO_MAX:
                        ratio = ANCHO_MAX / float(img.width)
                        alto = int(float(img.height) * ratio)
                        img = img.resize((ANCHO_MAX, alto), Image.Resampling.LANCZOS)
                    
                    buffer = BytesIO()
                    img.save(buffer, format="JPEG", quality=75, optimize=True)
                    cbz.writestr(f"{os.path.splitext(archivo)[0]}.jpg", buffer.getvalue())
        
        peso = os.path.getsize(ruta_cbz) / (1024 * 1024)
        resultados.append(f"{nombre_cbz} ({len(grupo)} págs) - {peso:.2f} MB")

    return "\n".join(resultados)