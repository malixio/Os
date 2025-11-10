"""
SOKIDS - Sistema de Temas y Estilos
Define todos los colores, fuentes y estilos visuales
"""

class ColorTheme:
    """Temas de color para SOKIDS"""
    
    # Tema principal - Azul educativo
    PRIMARY = {
        'bg_main': '#2E86AB',
        'bg_dark': '#1A535C',
        'bg_light': '#A8DADC',
        'accent': '#FF9F1C',
        'success': '#2EC4B6',
        'warning': '#E71D36',
        'text_light': '#FFFFFF',
        'text_dark': '#000000'
    }
    
    # Tema de botones por categoría
    BUTTONS = {
        'games': '#FF9F1C',      # Naranja - Juegos
        'browser': '#2EC4B6',    # Verde azulado - Navegador
        'library': '#E71D36',    # Rojo - Biblioteca
        'art': '#9B5DE5',        # Púrpura - Arte
        'math': '#F15BB5',       # Rosa - Matemáticas
        'settings': '#00BBF9',   # Azul - Configuración
        'exit': '#FF6B6B'        # Rojo claro - Salir
    }
    
    # Gradientes para fondos
    GRADIENTS = {
        'main': ['#2E86AB', '#1A535C'],
        'header': ['#2E86AB', '#4ECDC4'],
        'panel': ['#A8DADC', '#FFFFFF']
    }

class FontTheme:
    """Configuración de fuentes para SOKIDS"""
    
    # Familias de fuentes
    FAMILIES = {
        'primary': 'Arial',
        'title': 'Comic Sans MS',
        'fun': 'Kristen ITC',
        'clean': 'Segoe UI'
    }
    
    # Tamaños de fuentes
    SIZES = {
        'title': 24,
        'subtitle': 14,
        'button': 12,
        'normal': 11,
        'small': 9
    }
    
    # Estilos de fuentes
    STYLES = {
        'bold': 'bold',
        'normal': 'normal',
        'italic': 'italic'
    }

class WidgetStyles:
    """Estilos predefinidos para widgets"""
    
    @staticmethod
    def get_button_style(bg_color, font_size=12, width=18, height=3):
        """Estilo consistente para botones"""
        return {
            'font': (FontTheme.FAMILIES['primary'], font_size, FontTheme.STYLES['bold']),
            'bg': bg_color,
            'fg': ColorTheme.PRIMARY['text_light'],
            'width': width,
            'height': height,
            'relief': 'raised',
            'borderwidth': 3,
            'cursor': 'hand2'
        }
    
    @staticmethod
    def get_label_style(font_size=11, bg_color=None, fg_color=None):
        """Estilo consistente para labels"""
        return {
            'font': (FontTheme.FAMILIES['primary'], font_size, FontTheme.STYLES['normal']),
            'bg': bg_color or ColorTheme.PRIMARY['bg_main'],
            'fg': fg_color or ColorTheme.PRIMARY['text_light']
        }
    
    @staticmethod
    def get_frame_style(bg_color=None):
        """Estilo consistente para frames"""
        return {
            'bg': bg_color or ColorTheme.PRIMARY['bg_main']
        }

# Instancia global del tema
CURRENT_THEME = ColorTheme()
CURRENT_FONTS = FontTheme()