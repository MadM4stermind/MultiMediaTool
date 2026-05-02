#multimediatool/src/core/video.py
"""
Módulo de procesamiento de video usando FFmpeg
Funciones para conversión de video, compresión y creación de APNG
"""

import ffmpeg
import os


def compress_video(input_path: str, output_path: str, bitrate: str = "1M") -> bool:
    """
    Comprime un video con FFmpeg
    
    Args:
        input_path: Ruta del archivo de entrada
        output_path: Ruta del archivo de salida
        bitrate: Bitrate destino (ej: '1M', '500k')
    
    Returns:
        True si se completó exitosamente, False en caso contrario
    """
    try:
        stream = ffmpeg.input(input_path)
        stream = ffmpeg.output(stream, output_path, video_bitrate=bitrate)
        ffmpeg.run(stream, overwrite_output=True, quiet=True)
        return True
    except Exception as e:
        print(f"Error al comprimir video: {e}")
        return False


def create_apng_from_video(input_path: str, output_path: str, fps: int = 10) -> bool:
    """
    Crea un APNG (Animated PNG) a partir de un video
    
    Args:
        input_path: Ruta del archivo de video
        output_path: Ruta del archivo APNG de salida
        fps: Fotogramas por segundo
    
    Returns:
        True si se completó exitosamente, False en caso contrario
    """
    try:
        stream = ffmpeg.input(input_path)
        stream = ffmpeg.filter(stream, 'fps', fps)
        stream = ffmpeg.output(stream, output_path)
        ffmpeg.run(stream, overwrite_output=True, quiet=True)
        return True
    except Exception as e:
        print(f"Error al crear APNG: {e}")
        return False


def convert_video_format(input_path: str, output_path: str, codec: str = "libx264") -> bool:
    """
    Convierte un video a otro formato/códec
    
    Args:
        input_path: Ruta del archivo de entrada
        output_path: Ruta del archivo de salida
        codec: Códec destino (ej: 'libx264', 'libx265')
    
    Returns:
        True si se completó exitosamente, False en caso contrario
    """
    try:
        stream = ffmpeg.input(input_path)
        stream = ffmpeg.output(stream, output_path, vcodec=codec)
        ffmpeg.run(stream, overwrite_output=True, quiet=True)
        return True
    except Exception as e:
        print(f"Error al convertir video: {e}")
        return False
