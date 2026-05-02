#multimediatool/src/core/utils.py
"""
Módulo de utilidades
Ordenamiento natural, validación de rutas, y funciones auxiliares
"""

import os
import re
from pathlib import Path


def natural_sort_key(text: str) -> list:
    """
    Genera una clave de ordenamiento para ordenamiento natural
    (ej: archivo1, archivo2, archivo10 en lugar de archivo1, archivo10, archivo2)
    
    Args:
        text: Texto a procesar
    
    Returns:
        Lista de clave para ordenamiento natural
    """
    return [int(c) if c.isdigit() else c.lower() for c in re.split('([0-9]+)', text)]


def natural_sort(items: list) -> list:
    """
    Ordena una lista usando ordenamiento natural
    
    Args:
        items: Lista de elementos a ordenar
    
    Returns:
        Lista ordenada naturalmente
    """
    return sorted(items, key=natural_sort_key)


def validate_file_path(file_path: str, must_exist: bool = False) -> bool:
    """
    Valida que una ruta de archivo sea válida
    
    Args:
        file_path: Ruta a validar
        must_exist: Si True, el archivo debe existir
    
    Returns:
        True si es válida, False en caso contrario
    """
    try:
        path = Path(file_path)
        
        if must_exist:
            return path.exists()
        
        # Verificar que la ruta padre sea válida
        if path.parent != Path('.'):
            return path.parent.exists() or str(path.parent) == '.'
        
        return True
    except Exception:
        return False


def validate_directory(dir_path: str, create_if_missing: bool = False) -> bool:
    """
    Valida que una ruta de directorio sea válida
    
    Args:
        dir_path: Ruta del directorio a validar
        create_if_missing: Si True, crea el directorio si no existe
    
    Returns:
        True si es válido o se creó exitosamente, False en caso contrario
    """
    try:
        path = Path(dir_path)
        
        if path.exists():
            return path.is_dir()
        
        if create_if_missing:
            path.mkdir(parents=True, exist_ok=True)
            return True
        
        return False
    except Exception:
        return False


def get_file_extension(file_path: str) -> str:
    """
    Obtiene la extensión de un archivo
    
    Args:
        file_path: Ruta del archivo
    
    Returns:
        Extensión sin el punto (ej: 'png', 'mp4')
    """
    return Path(file_path).suffix.lstrip('.')


def get_supported_formats() -> dict:
    """
    Retorna los formatos soportados por cada tipo de media
    
    Returns:
        Diccionario con tipos de media y sus formatos soportados
    """
    return {
        'images': ['png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'],
        'videos': ['mp4', 'avi', 'mov', 'mkv', 'flv', 'wmv'],
        'audio': ['mp3', 'wav', 'aac', 'flac', 'ogg']
    }
