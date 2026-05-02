#multimediatool/src/ui/styles.py
"""
Módulo de estilos y temas para la interfaz gráfica
Define colores, fuentes y esquemas de diseño
"""

# Paleta de colores
COLORS = {
    'primary': '#2E86AB',      # Azul principal
    'secondary': '#A23B72',    # Púrpura secundario
    'success': '#06A77D',      # Verde éxito
    'warning': '#F18F01',      # Naranja advertencia
    'danger': '#C1121F',       # Rojo peligro
    'light': '#F0F0F0',        # Gris claro
    'dark': '#1A1A1A',         # Gris oscuro
    'background': '#FFFFFF',   # Fondo blanco
    'border': '#CCCCCC'        # Borde gris
}

# Fuentes
FONTS = {
    'title': ('Arial', 18, 'bold'),
    'heading': ('Arial', 14, 'bold'),
    'normal': ('Arial', 11),
    'small': ('Arial', 9),
    'mono': ('Courier New', 10)
}

# Temas predefinidos
THEMES = {
    'light': {
        'bg': COLORS['background'],
        'fg': COLORS['dark'],
        'primary': COLORS['primary'],
        'secondary': COLORS['secondary']
    },
    'dark': {
        'bg': COLORS['dark'],
        'fg': COLORS['light'],
        'primary': COLORS['primary'],
        'secondary': COLORS['secondary']
    }
}

# Espaciado
SPACING = {
    'xs': 5,
    'sm': 10,
    'md': 15,
    'lg': 20,
    'xl': 30
}


def get_button_style(primary: bool = False) -> dict:
    """
    Retorna estilos para botones
    
    Args:
        primary: Si True, usa el color primario
    
    Returns:
        Diccionario con estilos del botón
    """
    return {
        'bg': COLORS['primary'] if primary else COLORS['light'],
        'fg': 'white' if primary else COLORS['dark'],
        'font': FONTS['normal'],
        'relief': 'raised',
        'bd': 1
    }


def get_label_style(size: str = 'normal') -> dict:
    """
    Retorna estilos para etiquetas
    
    Args:
        size: Tamaño de la etiqueta ('small', 'normal', 'heading', 'title')
    
    Returns:
        Diccionario con estilos de la etiqueta
    """
    return {
        'font': FONTS.get(size, FONTS['normal']),
        'fg': COLORS['dark'],
        'bg': COLORS['background']
    }


def get_entry_style() -> dict:
    """
    Retorna estilos para campos de entrada
    
    Returns:
        Diccionario con estilos del campo
    """
    return {
        'font': FONTS['normal'],
        'bd': 1,
        'relief': 'solid',
        'bg': COLORS['light'],
        'fg': COLORS['dark']
    }
