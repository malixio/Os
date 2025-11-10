import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import json
import os
from pathlib import Path
from src.components.user_management.user_data import UserStore

class UserCreationWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = tk.Toplevel(parent)
        self.window.title("SOKIDS OS - Nuevo Usuario")
        self.window.geometry("500x650")
        self.window.resizable(False, False)
        
        # Colores del sistema operativo
        self.colors = {
            'bg_primary': '#1a1a2e',      # Azul oscuro
            'bg_secondary': '#16213e',     # Azul medio oscuro
            'accent': '#0f3460',           # Azul acento
            'accent_light': '#53a8b6',     # Azul claro
            'text_primary': '#ffffff',     # Blanco
            'text_secondary': '#e4e4e4',   # Gris claro
            'success': '#5efc8d',          # Verde
            'error': '#ff6b6b',            # Rojo
            'warning': '#ffd93d',          # Amarillo
        }
        
        self.window.configure(bg=self.colors['bg_primary'])
        
        # Centrar la ventana
        self.center_window()
        
        # Crear la interfaz
        self.create_widgets()

    def center_window(self):
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f'{width}x{height}+{x}+{y}')

    def create_styled_entry(self, parent, show=None):
        """Crea un entry con estilo personalizado"""
        frame = tk.Frame(parent, bg=self.colors['accent'], bd=0)
        entry = tk.Entry(frame, 
                        bg=self.colors['bg_secondary'],
                        fg=self.colors['text_primary'],
                        insertbackground=self.colors['accent_light'],
                        font=('Segoe UI', 11),
                        relief=tk.FLAT,
                        bd=0,
                        show=show if show else '')
        entry.pack(padx=2, pady=2, fill=tk.BOTH, expand=True)
        
        # Efectos hover
        def on_enter(e):
            frame.config(bg=self.colors['accent_light'])
        def on_leave(e):
            frame.config(bg=self.colors['accent'])
            
        entry.bind('<FocusIn>', on_enter)
        entry.bind('<FocusOut>', on_leave)
        
        return frame, entry

    def create_styled_button(self, parent, text, command, style='primary'):
        """Crea un botón con estilo personalizado"""
        if style == 'primary':
            bg_color = self.colors['accent_light']
            hover_color = '#6bc4d4'
        else:
            bg_color = self.colors['accent']
            hover_color = self.colors['accent_light']
            
        button = tk.Button(parent,
                          text=text,
                          command=command,
                          bg=bg_color,
                          fg=self.colors['text_primary'],
                          font=('Segoe UI', 10, 'bold'),
                          relief=tk.FLAT,
                          bd=0,
                          padx=20,
                          pady=12,
                          cursor='hand2',
                          activebackground=hover_color,
                          activeforeground=self.colors['text_primary'])
        
        # Efectos hover
        def on_enter(e):
            button.config(bg=hover_color)
        def on_leave(e):
            button.config(bg=bg_color)
            
        button.bind('<Enter>', on_enter)
        button.bind('<Leave>', on_leave)
        
        return button

    def create_widgets(self):
        # Frame principal
        main_frame = tk.Frame(self.window, bg=self.colors['bg_primary'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Icono
        icon_label = tk.Label(header_frame,
                             text="👤",
                             font=('Arial', 40),
                             fg=self.colors['accent_light'],
                             bg=self.colors['bg_primary'])
        icon_label.pack()
        
        # Título
        title_label = tk.Label(header_frame,
                              text="Crear Nueva Cuenta",
                              font=('Segoe UI', 24, 'bold'),
                              fg=self.colors['text_primary'],
                              bg=self.colors['bg_primary'])
        title_label.pack(pady=(10, 0))
        
        subtitle = tk.Label(header_frame,
                           text="Completa el formulario para registrarte",
                           font=('Segoe UI', 10),
                           fg=self.colors['text_secondary'],
                           bg=self.colors['bg_primary'])
        subtitle.pack(pady=(5, 0))
        
        # Formulario
        form_frame = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        form_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        
        # Nombre
        tk.Label(form_frame, 
                text="NOMBRE COMPLETO", 
                font=('Segoe UI', 9, 'bold'),
                fg=self.colors['text_secondary'], 
                bg=self.colors['bg_primary']).pack(anchor='w', pady=(0, 5))
        self.name_frame, self.name_entry = self.create_styled_entry(form_frame)
        self.name_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Edad
        tk.Label(form_frame, 
                text="EDAD", 
                font=('Segoe UI', 9, 'bold'),
                fg=self.colors['text_secondary'], 
                bg=self.colors['bg_primary']).pack(anchor='w', pady=(0, 5))
        self.age_frame, self.age_entry = self.create_styled_entry(form_frame)
        self.age_frame.pack(fill=tk.X, pady=(0, 15))
        
    # Tipo de usuario: opción eliminada de la interfaz.
    # Los usuarios creados aquí recibirán internamente el tipo por defecto 'Niño'.
        
        # Contraseña
        tk.Label(form_frame, 
                text="CONTRASEÑA", 
                font=('Segoe UI', 9, 'bold'),
                fg=self.colors['text_secondary'], 
                bg=self.colors['bg_primary']).pack(anchor='w', pady=(0, 5))
        self.password_frame, self.password_entry = self.create_styled_entry(form_frame, show="●")
        self.password_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Confirmar Contraseña
        tk.Label(form_frame, 
                text="CONFIRMAR CONTRASEÑA", 
                font=('Segoe UI', 9, 'bold'),
                fg=self.colors['text_secondary'], 
                bg=self.colors['bg_primary']).pack(anchor='w', pady=(0, 5))
        self.confirm_password_frame, self.confirm_password_entry = self.create_styled_entry(form_frame, show="●")
        self.confirm_password_frame.pack(fill=tk.X, pady=(0, 25))
        
        # Botones
        button_frame = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        cancel_btn = self.create_styled_button(button_frame, "CANCELAR", 
                                               self.window.destroy, 'secondary')
        cancel_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        create_btn = self.create_styled_button(button_frame, "CREAR CUENTA", 
                                               self.create_user, 'primary')
        create_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))

    def create_user(self):
        # Validar campos
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        # La selección de tipo ya no existe en la UI; asignar tipo por defecto 'Niño'
        user_type = 'Niño'

        # Validaciones
        if not name or not age or not password:
            self.show_custom_message("Campos Incompletos", 
                                    "Por favor completa todos los campos", 
                                    "error")
            return

        try:
            age = int(age)
            if age <= 0:
                raise ValueError()
        except ValueError:
            self.show_custom_message("Edad Inválida", 
                                    "La edad debe ser un número válido mayor a 0", 
                                    "error")
            return

        if password != confirm_password:
            self.show_custom_message("Error de Contraseña", 
                                    "Las contraseñas no coinciden", 
                                    "error")
            return

        # Crear estructura del usuario
        user_data = {
            "name": name,
            "age": age,
            "type": user_type,
            "password": password  # En una aplicación real, esto debería estar encriptado
        }

        # Guardar usuario
        self.save_user(user_data)

    def save_user(self, user_data):
        try:
            UserStore.add_user(user_data)
        except ValueError:
            self.show_custom_message("Usuario Existente", "Ya existe un usuario con ese nombre", "error")
            return
        except Exception as e:
            self.show_custom_message("Error", f"No se pudo guardar el usuario: {e}", "error")
            return

        self.show_custom_message("¡Cuenta Creada!", 
                                f"Bienvenido al sistema, {user_data['name']}", 
                                "success")
        self.window.destroy()

    def show_custom_message(self, title, message, msg_type="info"):
        """Muestra un mensaje personalizado con el estilo del SO"""
        msg_window = tk.Toplevel(self.window)
        msg_window.title(title)
        msg_window.geometry("400x200")
        msg_window.resizable(False, False)
        msg_window.configure(bg=self.colors['bg_primary'])
        
        # Hacer que sea modal
        msg_window.transient(self.window)
        msg_window.grab_set()
        
        self.center_message_window(msg_window)
        
        # Icono según el tipo
        icons = {
            "success": "✓",
            "error": "✕",
            "info": "ⓘ",
            "warning": "⚠"
        }
        
        icon_colors = {
            "success": self.colors['success'],
            "error": self.colors['error'],
            "info": self.colors['accent_light'],
            "warning": self.colors['warning']
        }
        
        # Frame principal
        main_frame = tk.Frame(msg_window, bg=self.colors['bg_primary'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Icono
        icon_label = tk.Label(main_frame,
                             text=icons.get(msg_type, "ⓘ"),
                             font=('Arial', 40),
                             fg=icon_colors.get(msg_type, self.colors['accent_light']),
                             bg=self.colors['bg_primary'])
        icon_label.pack(pady=(0, 15))
        
        # Mensaje
        msg_label = tk.Label(main_frame,
                            text=message,
                            font=('Segoe UI', 11),
                            fg=self.colors['text_primary'],
                            bg=self.colors['bg_primary'],
                            justify=tk.CENTER)
        msg_label.pack(pady=(0, 20))
        
        # Botón OK
        ok_btn = self.create_styled_button(main_frame, "OK", msg_window.destroy, 'primary')
        ok_btn.pack()
        
    def center_message_window(self, window):
        """Centra la ventana de mensaje"""
        window.update_idletasks()
        width = window.winfo_width()
        height = window.winfo_height()
        x = (window.winfo_screenwidth() // 2) - (width // 2)
        y = (window.winfo_screenheight() // 2) - (height // 2)
        window.geometry(f'{width}x{height}+{x}+{y}')


# Ejemplo de uso
if __name__ == "__main__":
    root = tk.Tk()
    root.title("SOKIDS OS")
    root.geometry("600x400")
    
    # Aplicar tema oscuro a la ventana principal
    root.configure(bg='#1a1a2e')
    
    # Botón para abrir la ventana de creación de usuario
    open_btn = tk.Button(root, 
                         text="Crear Nuevo Usuario",
                         command=lambda: UserCreationWindow(root),
                         bg='#53a8b6',
                         fg='#ffffff',
                         font=('Segoe UI', 12, 'bold'),
                         padx=20,
                         pady=10,
                         relief=tk.FLAT,
                         cursor='hand2')
    open_btn.pack(expand=True)
    
    root.mainloop()