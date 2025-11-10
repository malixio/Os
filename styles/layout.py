"""
SOKIDS - Diseño y Distribución de Interfaces
Define layouts y estructuras de ventanas
"""

import tkinter as tk
import sys
import os

# Añadir el directorio raíz del proyecto al PYTHONPATH
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

from styles.themes import ColorTheme, FontTheme

class LayoutManager:
    """Gestiona el diseño y distribución de elementos"""
    
    def __init__(self):
        self.theme = ColorTheme()
        self.fonts = FontTheme()
    
    def setup_main_window(self, root):
        """Configurar ventana principal"""
        root.title("🎮 SOKIDS - ZONA SEGURA")
        root.geometry("800x600")
        root.configure(bg=self.theme.PRIMARY['bg_main'])
        # root.attributes('-fullscreen', True)  # Descomentar para fullscreen
    
    def create_header(self, parent, title, subtitle=None):
        """Crear cabecera de ventana"""
        header_frame = tk.Frame(parent, bg=self.theme.PRIMARY['bg_main'])
        header_frame.pack(fill=tk.X)
        
        # Título principal
        title_label = tk.Label(
            header_frame,
            text=title,
            font=(self.fonts.FAMILIES['primary'], self.fonts.SIZES['title'], 'bold'),
            bg=self.theme.PRIMARY['bg_main'],
            fg=self.theme.PRIMARY['text_light'],
            pady=30
        )
        title_label.pack(fill=tk.X)
        
        # Subtítulo (opcional)
        if subtitle:
            subtitle_label = tk.Label(
                header_frame,
                text=subtitle,
                font=(self.fonts.FAMILIES['primary'], self.fonts.SIZES['subtitle']),
                bg=self.theme.PRIMARY['bg_main'],
                fg=self.theme.PRIMARY['text_light'],
                pady=10
            )
            subtitle_label.pack()
        
        return header_frame
    
    def create_modal_window(self, parent, title, size="500x400", bg_color=None):
        """Crear ventana modal consistente"""
        modal = tk.Toplevel(parent)
        modal.title(title)
        modal.geometry(size)
        modal.configure(bg=bg_color or self.theme.PRIMARY['bg_main'])
        modal.resizable(False, False)
        
        return modal
    
    def create_centered_frame(self, parent, bg_color=None):
        """Crear frame centrado"""
        frame = tk.Frame(parent, bg=bg_color or self.theme.PRIMARY['bg_main'])
        frame.pack(expand=True, fill=tk.BOTH, padx=50, pady=20)
        return frame