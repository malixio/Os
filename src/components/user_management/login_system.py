import tkinter as tk
from tkinter import ttk, messagebox
import json
from pathlib import Path
from src.config_manager import ConfigManager
from src.components.user_management.user_data import UserStore

class LoginSystem:
    def __init__(self, parent, callback=None):
        self.parent = parent
        self.callback = callback
        # Config manager para obtener password parental por defecto
        try:
            self.config = ConfigManager()
        except Exception:
            self.config = None

        # Cargar usuarios desde el almacenamiento centralizado
        try:
            self.users = UserStore.load_users()
        except Exception:
            self.users = []
        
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
        
    # La gestión de usuarios (carga/guardado) ahora está en `UserStore` (user_data.py)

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

    def show_login(self):
        """Muestra la ventana de inicio de sesión

        Si no hay usuarios registrados, muestra directamente el formulario de registro
        (esto permite arrancar creando la primera cuenta en lugar de autogenerarla).
        """
        # Si no hay usuarios guardados, ir directamente a registro
        try:
            users = UserStore.load_users()
        except Exception:
            users = []
        if not users:
            self.show_register()
            return

        self.login_window = self.parent if isinstance(self.parent, tk.Toplevel) else tk.Toplevel(self.parent)
        self.login_window.title("SOKIDS OS - Login")
        # Mostrar en pantalla completa para el login
        try:
            self.login_window.attributes('-fullscreen', True)
        except Exception:
            # Fallback a tamaño fijo si la plataforma no soporta fullscreen
            self.login_window.geometry("450x550")
            self.login_window.resizable(False, False)

        self.login_window.configure(bg=self.colors['bg_primary'])
        self.login_window.protocol("WM_DELETE_WINDOW", lambda: None)

        # Fondo que ocupa toda la ventana
        bg_frame = tk.Frame(self.login_window, bg=self.colors['bg_primary'])
        bg_frame.pack(fill=tk.BOTH, expand=True)

        # Contenedor centrado para el formulario con ancho máximo razonable
        main_frame = tk.Frame(bg_frame, bg=self.colors['bg_primary'])
        main_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Header con logo
        header_frame = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Logo/Icono (simulado con texto)
        logo_label = tk.Label(header_frame, 
                             text="◆",
                             font=('Arial', 48),
                             fg=self.colors['accent_light'],
                             bg=self.colors['bg_primary'])
        logo_label.pack()
        
        # Título
        title_label = tk.Label(main_frame, 
                              text="SOKIDS OS", 
                              font=('Segoe UI', 28, 'bold'),
                              fg=self.colors['text_primary'],
                              bg=self.colors['bg_primary'])
        title_label.pack(pady=(0, 5))
        
        # Subtítulo
        subtitle_label = tk.Label(main_frame, 
                                 text="Sistema Operativo Educativo", 
                                 font=('Segoe UI', 10),
                                 fg=self.colors['text_secondary'],
                                 bg=self.colors['bg_primary'])
        subtitle_label.pack(pady=(0, 40))
        
        # Campos de entrada
        # Usuario
        user_label = tk.Label(main_frame, 
                             text="USUARIO",
                             font=('Segoe UI', 9, 'bold'),
                             fg=self.colors['text_secondary'],
                             bg=self.colors['bg_primary'])
        user_label.pack(anchor='w', pady=(0, 5))
        
        self.username_frame, self.username_entry = self.create_styled_entry(main_frame)
        self.username_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Contraseña
        pass_label = tk.Label(main_frame,
                             text="CONTRASEÑA",
                             font=('Segoe UI', 9, 'bold'),
                             fg=self.colors['text_secondary'],
                             bg=self.colors['bg_primary'])
        pass_label.pack(anchor='w', pady=(0, 5))
        
        self.password_frame, self.password_entry = self.create_styled_entry(main_frame, show="●")
        self.password_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Bind Enter key
        self.password_entry.bind('<Return>', lambda e: self.login())
        
        # Botones
        login_btn = self.create_styled_button(main_frame, "INICIAR SESIÓN", self.login, 'primary')
        login_btn.pack(fill=tk.X, pady=(0, 10))
        
        # Footer
        footer_label = tk.Label(main_frame,
                               text="© 2024 SOKIDS OS",
                               font=('Segoe UI', 8),
                               fg=self.colors['text_secondary'],
                               bg=self.colors['bg_primary'])
        footer_label.pack(side=tk.BOTTOM, pady=(20, 0))
                  
    def show_register(self):
        """Muestra la ventana de registro"""
        self.register_window = tk.Toplevel(self.parent)
        self.register_window.title("SOKIDS OS - Nuevo Usuario")
        # Intentar abrir en pantalla completa para una experiencia consistente
        try:
            self.register_window.attributes('-fullscreen', True)
        except Exception:
            # Fallback a tamaño grande si no soporta fullscreen
            self.register_window.geometry("900x700")
        self.register_window.resizable(False, False)
        self.register_window.configure(bg=self.colors['bg_primary'])

        # Fondo que ocupa toda la ventana
        bg_frame = tk.Frame(self.register_window, bg=self.colors['bg_primary'])
        bg_frame.pack(fill=tk.BOTH, expand=True)

        # Contenedor centrado para el formulario con ancho máximo razonable
        main_frame = tk.Frame(bg_frame, bg=self.colors['bg_primary'])
        main_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Header
        header_frame = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        header_frame.pack(fill=tk.X, pady=(0, 30))
        
        # Título
        title_label = tk.Label(header_frame,
                              text="Crear Nueva Cuenta",
                              font=('Segoe UI', 24, 'bold'),
                              fg=self.colors['text_primary'],
                              bg=self.colors['bg_primary'])
        title_label.pack()
        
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
        tk.Label(form_frame, text="NOMBRE COMPLETO", font=('Segoe UI', 9, 'bold'),
                fg=self.colors['text_secondary'], bg=self.colors['bg_primary']).pack(anchor='w', pady=(0, 5))
        self.reg_name_frame, self.reg_name_entry = self.create_styled_entry(form_frame)
        self.reg_name_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Edad
        tk.Label(form_frame, text="EDAD", font=('Segoe UI', 9, 'bold'),
                fg=self.colors['text_secondary'], bg=self.colors['bg_primary']).pack(anchor='w', pady=(0, 5))
        self.reg_age_frame, self.reg_age_entry = self.create_styled_entry(form_frame)
        self.reg_age_frame.pack(fill=tk.X, pady=(0, 15))
        
    # Nota: la selección de tipo de usuario se ha eliminado por defecto.
    # Todos los usuarios creados desde aquí recibirán el tipo interno por defecto ("Niño").
        
        # Contraseña
        tk.Label(form_frame, text="CONTRASEÑA", font=('Segoe UI', 9, 'bold'),
                fg=self.colors['text_secondary'], bg=self.colors['bg_primary']).pack(anchor='w', pady=(0, 5))
        self.reg_password_frame, self.reg_password_entry = self.create_styled_entry(form_frame, show="●")
        self.reg_password_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Confirmar Contraseña
        tk.Label(form_frame, text="CONFIRMAR CONTRASEÑA", font=('Segoe UI', 9, 'bold'),
                fg=self.colors['text_secondary'], bg=self.colors['bg_primary']).pack(anchor='w', pady=(0, 5))
        self.reg_confirm_frame, self.reg_confirm_password = self.create_styled_entry(form_frame, show="●")
        self.reg_confirm_frame.pack(fill=tk.X, pady=(0, 25))
        
        # Botones
        button_frame = tk.Frame(main_frame, bg=self.colors['bg_primary'])
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        cancel_btn = self.create_styled_button(button_frame, "CANCELAR", 
                                               self.register_window.destroy, 'secondary')
        cancel_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        create_btn = self.create_styled_button(button_frame, "CREAR CUENTA", 
                                               self.register_user, 'primary')
        create_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))
                  
    def login(self):
        """Verifica las credenciales e inicia sesión"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        # Obtener la lista actualizada de usuarios
        users = UserStore.load_users()
        user = next((u for u in users if u.get('name') == username), None)
        
        if user and user['password'] == password:
            self.show_custom_message("¡Bienvenido!", 
                                    f"Inicio de sesión exitoso\n\n{username}", 
                                    "success")
            if self.callback:
                self.callback(user)
            # Cerrar la ventana de login
            try:
                self.login_window.destroy()
            except Exception:
                pass
            return True
        else:
            self.show_custom_message("Error de Acceso", 
                                    "Usuario o contraseña incorrectos\n\nPor favor, verifica tus credenciales", 
                                    "error")
            return False
            
    def register_user(self):
        """Registra un nuevo usuario"""
        # Obtener datos del formulario
        name = self.reg_name_entry.get().strip()
        age = self.reg_age_entry.get().strip()
        password = self.reg_password_entry.get()
        confirm_password = self.reg_confirm_password.get()
        # Los nuevos perfiles creados desde el sistema siempre serán 'Niño'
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
            
        # Verificar si el usuario ya existe
        if UserStore.user_exists(name):
            self.show_custom_message("Usuario Existente", 
                                    "Ya existe un usuario con ese nombre", 
                                    "error")
            return

        # Crear nuevo usuario
        new_user = {
            'name': name,
            'age': age,
            'type': user_type,
            'password': password
        }

        # Agregar usando el UserStore
        try:
            UserStore.add_user(new_user)
        except ValueError:
            self.show_custom_message("Usuario Existente", "Ya existe un usuario con ese nombre", "error")
            return
        except Exception as e:
            self.show_custom_message("Error", f"No se pudo guardar el usuario: {e}", "error")
            return
        
        self.show_custom_message("¡Cuenta Creada!", 
                                f"Bienvenido al sistema, {name}", 
                                "success")
        # Si es la primera cuenta creada (no había usuarios antes), llamar al callback
        try:
            current_users = UserStore.load_users()
        except Exception:
            current_users = []

        if len(current_users) == 1 and self.callback:
            try:
                self.callback(new_user)
            except Exception:
                pass

        self.register_window.destroy()
        
    def show_custom_message(self, title, message, msg_type="info"):
        """Muestra un mensaje personalizado con el estilo del SO"""
        msg_window = tk.Toplevel(self.parent)
        msg_window.title(title)
        msg_window.geometry("400x200")
        msg_window.resizable(False, False)
        msg_window.configure(bg=self.colors['bg_primary'])
        
        self.center_window(msg_window)
        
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
        
    def center_window(self, window):
        """Centra una ventana en la pantalla"""
        window.update_idletasks()
        width = window.winfo_width()
        height = window.winfo_height()
        x = (window.winfo_screenwidth() // 2) - (width // 2)
        y = (window.winfo_screenheight() // 2) - (height // 2)
        window.geometry(f'{width}x{height}+{x}+{y}')


# Ejemplo de uso
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()  # Ocultar ventana principal
    
    def on_login_success(user):
        print(f"Usuario logueado: {user}")
        root.quit()
    
    login_system = LoginSystem(root, on_login_success)
    login_system.show_login()
    
    root.mainloop()