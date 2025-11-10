"""
SOKIDS - Shell Principal
Lógica principal de la aplicación
"""

import tkinter as tk
from tkinter import messagebox, simpledialog
import subprocess
import sys
import os

# Importar módulos de estilo y configuración
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.config_manager import ConfigManager
from styles.layout import LayoutManager
from styles.themes import CURRENT_THEME, CURRENT_FONTS, WidgetStyles

class SokidsShell:
    def __init__(self):
        self.root = tk.Tk()
        self.config = ConfigManager()
        self.layout = LayoutManager()
        self.setup_shell()
        self.create_interface()
        
    def setup_shell(self):
        """Configurar la shell principal"""
        self.layout.setup_main_window(self.root)
        
    def create_interface(self):
        """Crear interfaz principal"""
        # Cabecera
        self.layout.create_header(
            self.root, 
            "🎮 SOKIDS - ZONA SEGURA 🎮", 
            "Aprendizaje Seguro y Divertido"
        )
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg=CURRENT_THEME.PRIMARY['bg_main'])
        main_frame.pack(expand=True, fill=tk.BOTH, padx=50, pady=20)
        
        # Botones de aplicaciones
        self.create_app_buttons(main_frame)
        
        # Panel inferior
        self.create_bottom_panel()
    
    def create_app_buttons(self, parent):
        """Crear botones de aplicaciones"""
        buttons_config = [
            # Columna 1
            [
                {"text": "🎮 Juegos Educativos", "command": self.launch_games, "color": CURRENT_THEME.BUTTONS['games']},
                {"text": "🌐 Navegador Seguro", "command": self.open_browser, "color": CURRENT_THEME.BUTTONS['browser']},
                {"text": "📚 Biblioteca Digital", "command": self.open_library, "color": CURRENT_THEME.BUTTONS['library']}
            ],
            # Columna 2
            [
                {"text": "🎨 Taller de Arte", "command": self.launch_paint, "color": CURRENT_THEME.BUTTONS['art']},
                {"text": "🔢 Matemáticas", "command": self.launch_math, "color": CURRENT_THEME.BUTTONS['math']},
                {"text": "⚙ Configuración", "command": self.open_settings, "color": CURRENT_THEME.BUTTONS['settings']}
            ]
        ]
        
        # Crear frame para las columnas
       