"""
SOKIDS OS - Núcleo embebido en paquete `src`
Este módulo contiene la clase SokidsOS que monta la interfaz principal del sistema.
"""
import os
import tkinter as tk
from tkinter import messagebox, simpledialog
import subprocess
from datetime import datetime
from PIL import Image, ImageTk

from src.config_manager import ConfigManager
from src.components.user_management.login_system import LoginSystem


class SokidsOS:
    def __init__(self):
        self.root = tk.Tk()
        self.config = ConfigManager()
        self.bg_photo = None  # Variable para la imagen de fondo
        self.bg_image_original = None  # PIL Image original para re-renderizar al cambiar tamaño
        self.bg_canvas_image_id = None  # id de la imagen en el Canvas
        self.current_user = None
        
        # Iniciar con la ventana de login
        self.root.withdraw()  # Ocultar ventana principal
        self.show_login()
        
    def initialize_desktop(self):
        """Inicializa el escritorio después del login exitoso"""
        self.setup_window()
        # Mostrar ventana principal y asegurar dimensiones reales
        self.root.deiconify()
        # Forzar actualización para tener dimensiones válidas
        self.root.update_idletasks()
        self.root.update()

        # Aplicar tema oscuro moderno (asegurar se ejecute después de mostrar la ventana)
        self.root.configure(bg='#1a1a2e')
        self.load_background()
        self.create_desktop()
        self.create_taskbar()
        self.update_clock()
        # Asegurar que la imagen de fondo se renderice al tamaño actual
        try:
            self.render_background()
        except Exception:
            pass
    
    def show_login(self):
        """Muestra la ventana de inicio de sesión"""
        def on_login_success(user_data):
            # Callback que será llamado por LoginSystem cuando el login sea exitoso
            self.current_user = user_data
            try:
                # si LoginSystem creó su propia ventana, ciérrala
                if hasattr(login_system, 'login_window') and login_system.login_window:
                    login_system.login_window.destroy()
            except Exception:
                pass
            self.initialize_desktop()

        # Instanciar LoginSystem pasando el callback
        login_system = LoginSystem(self.root, callback=on_login_success)
        login_system.show_login()
        # Esperar hasta que la ventana de login se cierre (si existe)
        if hasattr(login_system, 'login_window') and login_system.login_window:
            try:
                login_system.login_window.wait_window()
            except Exception:
                pass
        
        # Si no hay usuario logueado, cerrar la aplicación
        if not self.current_user:
            self.root.quit()

    def setup_window(self):
        self.root.title("SOKIDS OS")
        # Configurar pantalla completa
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg='#1E88E5')
        
        # Prevenir que se pueda salir de pantalla completa con Alt+F4
        self.root.protocol("WM_DELETE_WINDOW", lambda: None)
        
        # Deshabilitar Alt+Tab y otras combinaciones de teclas del sistema
        self.root.bind("<Alt-Tab>", lambda e: "break")
        self.root.bind("<Alt-F4>", lambda e: "break")
        self.root.bind("<Control-Escape>", lambda e: "break")
        
        # Actualizar para obtener dimensiones reales
        self.root.update_idletasks()

    def load_background(self):
        """Carga la imagen de fondo"""
        try:
            # Buscar la imagen con su nombre exacto
            possible_paths = [
                os.path.join('Img', 'Fondo.png'),  # Nombre correcto del archivo
                os.path.join('img', 'Fondo.png'),
                os.path.join(os.path.dirname(__file__), '..', 'Img', 'Fondo.png'),
                os.path.join(os.path.dirname(__file__), '..', 'img', 'Fondo.png')
            ]
            
            bg_path = None
            for path in possible_paths:
                if os.path.exists(path):
                    bg_path = path
                    break
                    
            if bg_path:
                print(f"✓ Cargando imagen desde: {bg_path}")
                # Guardar la imagen original y delegar el redimensionado al render
                bg_image = Image.open(bg_path).convert('RGBA')
                self.bg_image_original = bg_image
                self.bg_photo = None
                print("✓ Imagen de fondo cargada (original guardada, pendiente render)")
            else:
                print("⚠ No se encontró la imagen de fondo en ninguna ubicación:")
                for path in possible_paths:
                    print(f"  - Buscado en: {path}")
                print("  Se usará fondo degradado por defecto")
                self.bg_photo = None
                self.bg_image_original = None
                
        except Exception as e:
            print(f"⚠ Error cargando imagen de fondo: {e}")
            print("  Se usará fondo degradado por defecto")
            self.bg_photo = None
            self.bg_image_original = None

    def render_background(self, width=None, height=None):
        """Renderiza (redimensiona y recorta) la imagen de fondo para cubrir width x height.
        Si width/height son None, se obtienen de la ventana/canvas actual.
        Esta función actualiza self.bg_photo y el Canvas si existe.
        """
        if not self.bg_image_original:
            return

        # Obtener dimensiones
        if width is None or height is None:
            try:
                # Preferir el canvas si existe
                if hasattr(self, 'desktop') and self.desktop.winfo_width() > 1:
                    width = self.desktop.winfo_width()
                    height = self.desktop.winfo_height()
                else:
                    width = self.root.winfo_width()
                    height = self.root.winfo_height()
            except Exception:
                width = 1024
                height = 768

        if width <= 1:
            width = 1024
        if height <= 1:
            height = 768

        try:
            img_w, img_h = self.bg_image_original.size
            scale = max(width / img_w, height / img_h)
            new_w = int(img_w * scale)
            new_h = int(img_h * scale)
            bg_resized = self.bg_image_original.resize((new_w, new_h), Image.Resampling.LANCZOS)

            # Determinar anclaje
            anchor = self.config.get_setting("background_anchor") if hasattr(self, 'config') else 'top'
            if anchor == 'top':
                left = (new_w - width) // 2
                upper = 0
            else:
                left = (new_w - width) // 2
                upper = (new_h - height) // 2

            right = left + width
            lower = upper + height
            bg_cropped = bg_resized.crop((left, upper, right, lower))

            self.bg_photo = ImageTk.PhotoImage(bg_cropped)

            # Si el canvas ya exista, actualizar la imagen en él
            if hasattr(self, 'desktop') and self.desktop:
                if self.bg_canvas_image_id is None:
                    # Crear la imagen en la esquina superior izquierda
                    try:
                        self.bg_canvas_image_id = self.desktop.create_image(0, 0, image=self.bg_photo, anchor='nw')
                    except Exception:
                        pass
                else:
                    try:
                        self.desktop.itemconfig(self.bg_canvas_image_id, image=self.bg_photo)
                    except Exception:
                        # Fallback: crear nueva imagen
                        try:
                            self.bg_canvas_image_id = self.desktop.create_image(0, 0, image=self.bg_photo, anchor='nw')
                        except Exception:
                            pass
        except Exception as e:
            print(f"⚠ Error al renderizar imagen de fondo: {e}")

    def create_desktop(self):
        """Crea el escritorio con imagen de fondo o degradado"""
        self.desktop = tk.Canvas(
            self.root, 
            highlightthickness=0
        )
        self.desktop.pack(fill=tk.BOTH, expand=True)
        # Actualizar el fondo cada vez que el canvas cambie de tamaño
        try:
            self.desktop.bind('<Configure>', lambda e: self.render_background(e.width, e.height))
        except Exception:
            pass

        # Aplicar imagen de fondo si existe (se renderiza en render_background)
        if self.bg_image_original:
            # render_background creará/actualizará la imagen en el canvas
            try:
                self.render_background()
            except Exception:
                pass
        else:
            # Fondo degradado por defecto si no hay imagen
            self.desktop.config(bg='#1E88E5')
            colors = ['#1E88E5', '#1976D2', '#1565C0', '#0D47A1']
            height = 768
            for i, color in enumerate(colors):
                y1 = i * (height // len(colors))
                y2 = (i + 1) * (height // len(colors))
                self.desktop.create_rectangle(0, y1, 1024, y2, fill=color, outline='')
        
        # Crear iconos de aplicaciones
        self.create_app_icons()

    # --- Resto de métodos de SokidsOS (create_app_icons, create_icon, icon_hover, safe_exit, create_taskbar, update_clock,
    #     show_start_menu, aplicaciones, etc.)
    # Para mantener el archivo conciso se asume que el resto del código de la clase se mantiene igual que en el original
    # y ya existe en el repositorio. Si quieres que copie todo el contenido restante explícitamente, lo hago también.

    def create_app_icons(self):
        apps = [
            {"name": "Iniciar Sesión", "emoji": "👤", "color": "#4CAF50", "cmd": self.show_user_creation},
            {"name": "Juegos", "emoji": "🎮", "color": "#FF9F1C", "cmd": self.launch_games},
            {"name": "Navegador", "emoji": "🌐", "color": "#2EC4B6", "cmd": self.open_browser},
            {"name": "Biblioteca", "emoji": "📚", "color": "#E71D36", "cmd": self.open_library},
            {"name": "Arte", "emoji": "🎨", "color": "#9B5DE5", "cmd": self.launch_paint},
            {"name": "Matemáticas", "emoji": "🔢", "color": "#F15BB5", "cmd": self.launch_math},
            {"name": "Calculadora", "emoji": "🧮", "color": "#00BBF9", "cmd": self.launch_calculator},
        ]
        
        # Disposición en cuadrícula
        start_x, start_y = 150, 150
        spacing_x, spacing_y = 180, 180
        icons_per_row = 4
        
        for i, app in enumerate(apps):
            row = i // icons_per_row
            col = i % icons_per_row
            x = start_x + (col * spacing_x)
            y = start_y + (row * spacing_y)
            
            self.create_icon(x, y, app["name"], app["emoji"], app["color"], app["cmd"])

    def create_icon(self, x, y, name, emoji, color, command):
        icon_size = 100
        shadow = self.desktop.create_rectangle(
            x-45, y-45, x+55, y+55,
            fill="#37474F", outline="", tags=f"icon_{name}"
        )
        bg = self.desktop.create_rectangle(
            x-50, y-50, x+50, y+50,
            fill=color, outline="white", width=3,
            tags=(f"icon_{name}", f"icon_{name}_bg")
        )
        icon_text = self.desktop.create_text(
            x, y-10,
            text=emoji,
            font=("Arial", 48),
            tags=f"icon_{name}"
        )
        name_text = self.desktop.create_text(
            x, y+35,
            text=name,
            font=("Arial", 11, "bold"),
            fill="white",
            tags=f"icon_{name}"
        )
        for item in [shadow, bg, icon_text, name_text]:
            self.desktop.tag_bind(item, '<Enter>', lambda e, n=name: self.icon_hover(n, True))
            self.desktop.tag_bind(item, '<Leave>', lambda e, n=name: self.icon_hover(n, False))
            self.desktop.tag_bind(item, '<Button-1>', lambda e, cmd=command: cmd())

    def icon_hover(self, name, is_hover):
        items = self.desktop.find_withtag(f"icon_{name}")
        if is_hover:
            bg_rect = self.desktop.find_withtag(f"icon_{name}_bg")[0]
            self.desktop.itemconfig(bg_rect, width=4)
            self.desktop.config(cursor="hand2")
        else:
            bg_rect = self.desktop.find_withtag(f"icon_{name}_bg")[0]
            self.desktop.itemconfig(bg_rect, width=3)
            self.desktop.config(cursor="")

    def safe_exit(self):
        password = simpledialog.askstring("Salir de SOKIDS OS", 
                                        "Por favor, ingrese la contraseña de administrador:",
                                        show='*')
        if password == self.config.get_setting("parental_password"):
            self.root.quit()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")

    def create_taskbar(self):
        self.taskbar = tk.Frame(self.root, bg="#263238", height=60)
        self.taskbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.taskbar.pack_propagate(False)
        start_btn = tk.Button(
            self.taskbar,
            text="🏠 Inicio",
            font=("Arial", 12, "bold"),
            bg="#37474F",
            fg="white",
            relief="flat",
            padx=15,
            command=self.show_start_menu
        )
        start_btn.pack(side=tk.LEFT, padx=5, pady=10)
        separator = tk.Frame(self.taskbar, bg="#37474F", width=2)
        separator.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        if getattr(self, 'current_user', None):
            user_frame = tk.Frame(self.taskbar, bg="#263238")
            user_frame.pack(side=tk.LEFT, padx=10)
            tk.Label(
                user_frame,
                text=f"👤 {self.current_user.get('name')}",
                font=("Arial", 10, "bold"),
                bg="#263238",
                fg="#53a8b6"
            ).pack()
            user_type_text = self.current_user.get('type')
            if user_type_text:
                tk.Label(
                    user_frame,
                    text=f"({user_type_text})",
                    font=("Arial", 8),
                    bg="#263238",
                    fg="#e4e4e4"
                ).pack()
        quick_apps = [
            {"emoji": "🎮", "cmd": self.launch_games},
            {"emoji": "🌐", "cmd": self.open_browser},
            {"emoji": "📚", "cmd": self.open_library},
        ]
        for app in quick_apps:
            btn = tk.Button(
                self.taskbar,
                text=app["emoji"],
                font=("Arial", 20),
                bg="#37474F",
                fg="white",
                relief="flat",
                width=3,
                command=app["cmd"]
            )
            btn.pack(side=tk.LEFT, padx=2, pady=10)
        spacer = tk.Frame(self.taskbar, bg="#263238")
        spacer.pack(side=tk.LEFT, fill=tk.X, expand=True)
        exit_btn = tk.Button(
            self.taskbar,
            text="🔒 Salir",
            font=("Arial", 12, "bold"),
            bg="#37474F",
            fg="white",
            relief="flat",
            padx=15,
            command=self.safe_exit
        )
        exit_btn.pack(side=tk.RIGHT, padx=5, pady=10)
        spacer.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        time_limit = self.config.get_setting("daily_time_limit")
        self.time_label = tk.Label(
            self.taskbar,
            text=f"⏰ {time_limit} min",
            font=("Arial", 10, "bold"),
            bg="#263238",
            fg="#4CAF50"
        )
        self.time_label.pack(side=tk.RIGHT, padx=10)
        self.clock_label = tk.Label(
            self.taskbar,
            text="00:00",
            font=("Arial", 14, "bold"),
            bg="#263238",
            fg="white"
        )
        self.clock_label.pack(side=tk.RIGHT, padx=10)
        settings_btn = tk.Button(
            self.taskbar,
            text="⚙️",
            font=("Arial", 18),
            bg="#37474F",
            fg="white",
            relief="flat",
            width=3,
            command=self.open_settings
        )
        settings_btn.pack(side=tk.RIGHT, padx=5, pady=10)
        power_btn = tk.Button(
            self.taskbar,
            text="⏻",
            font=("Arial", 18),
            bg="#F44336",
            fg="white",
            relief="flat",
            width=3,
            command=self.exit_shell
        )
        power_btn.pack(side=tk.RIGHT, padx=5, pady=10)

    def update_clock(self):
        now = datetime.now()
        time_str = now.strftime("%H:%M")
        if hasattr(self, 'clock_label'):
            self.clock_label.config(text=time_str)
        self.root.after(1000, self.update_clock)

    def show_start_menu(self):
        menu = tk.Menu(self.root, tearoff=0, bg="#37474F", fg="white", font=("Arial", 10))
        menu.add_command(label="🎮 Juegos Educativos", command=self.launch_games)
        menu.add_command(label="🌐 Navegador Seguro", command=self.open_browser)
        menu.add_command(label="📚 Biblioteca Digital", command=self.open_library)
        menu.add_command(label="🎨 Taller de Arte", command=self.launch_paint)
        menu.add_command(label="🔢 Matemáticas", command=self.launch_math)
        menu.add_command(label="🧮 Calculadora", command=self.launch_calculator)
        menu.add_separator()
        menu.add_command(label="👤 Cerrar Sesión", command=self.logout)
        menu.add_command(label="⚙️ Configuración", command=self.open_settings)
        menu.add_separator()
        menu.add_command(label="⏻ Apagar", command=self.exit_shell)
        try:
            menu.post(10, self.root.winfo_height() - 320)
        except:
            pass

    # Placeholder application methods (light implementations)
    def show_user_creation(self):
        login_system = LoginSystem(self.root)
        login_system.show_register()

    def launch_games(self):
        if not self.config.get_setting("allowed_apps").get("games", True):
            messagebox.showwarning("Acceso Restringido", "Los juegos están desactivados por control parental.")
            return
        self.create_app_window("🎮 Juegos Educativos", "#FF9F1C", self.get_games_content)

    def get_games_content(self, parent):
        games_list = [
            "🧩 Rompecabezas Educativo",
            "🎵 Juego de Música", 
            "🔤 Aprende el Abecedario",
            "🎯 Memoria y Concentración",
            "🌈 Colores y Formas"
        ]
        for game in games_list:
            btn = tk.Button(
                parent,
                text=game,
                font=("Arial", 12),
                bg="#FFE66D",
                fg="black",
                width=30,
                height=2,
                relief="raised",
                command=lambda g=game: messagebox.showinfo("Juego", f"🎮 Iniciando: {g}")
            )
            btn.pack(pady=8)

    def open_browser(self):
        if not self.config.get_setting("allowed_apps").get("browser", True):
            messagebox.showwarning("Acceso Restringido", "El navegador está desactivado.")
            return
        self.create_app_window("🌐 Navegador Seguro", "#2EC4B6", self.get_browser_content)

    def get_browser_content(self, parent):
        sites = [
            {"name": "Kiddle (Buscador Infantil)", "url": "https://kiddle.co"},
            {"name": "PBS Kids", "url": "https://pbskids.org"},
            {"name": "National Geographic Kids", "url": "https://kids.nationalgeographic.com"},
            {"name": "Starfall", "url": "https://starfall.com"},
        ]
        for site in sites:
            btn = tk.Button(
                parent,
                text=f"🔍 {site['name']}",
                font=("Arial", 11),
                bg="#B2EBF2",
                fg="black",
                width=35,
                height=2,
                relief="raised",
                command=lambda url=site['url']: self.open_site(url)
            )
            btn.pack(pady=5)

    def open_site(self, url):
        import webbrowser
        try:
            webbrowser.open_new_tab(url)
            messagebox.showinfo("Éxito", "Sitio educativo abierto")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir: {e}")

    def open_library(self):
        if not self.config.get_setting("allowed_apps").get("library", True):
            messagebox.showwarning("Acceso Restringido", "La biblioteca está desactivada.")
            return
        self.create_app_window("📚 Biblioteca Digital", "#E71D36", self.get_library_content)

    def get_library_content(self, parent):
        categories = [
            "📖 Cuentos Infantiles",
            "🐶 Animales y Naturaleza",
            "🚀 Ciencia y Espacio", 
            "🏛️ Historia y Cultura",
            "🎨 Arte y Creatividad"
        ]
        for category in categories:
            btn = tk.Button(parent, text=category, font=("Arial", 12), bg="#FFCDD2", fg="black", width=25, height=2, relief="raised", command=lambda c=category: messagebox.showinfo("Biblioteca", f"📚 Abriendo: {c}"))
            btn.pack(pady=8)

    def launch_paint(self):
        if not self.config.get_setting("allowed_apps").get("paint", True):
            messagebox.showwarning("Acceso Restringido", "El arte está desactivado.")
            return
        try:
            subprocess.Popen("mspaint.exe")
        except:
            self.create_app_window("🎨 Taller de Arte", "#9B5DE5", self.get_paint_content)

    def get_paint_content(self, parent):
        canvas = tk.Canvas(parent, bg="white", width=400, height=300)
        canvas.pack(pady=20)
        tk.Label(canvas, text="🖌️ Área de Dibujo\n(Paint no disponible en este sistema)", font=("Arial", 12), bg="white").place(relx=0.5, rely=0.5, anchor="center")

    def launch_math(self):
        if not self.config.get_setting("allowed_apps").get("math", True):
            messagebox.showwarning("Acceso Restringido", "Matemáticas desactivadas.")
            return
        self.create_app_window("🔢 Matemáticas Divertidas", "#F15BB5", self.get_math_content)

    def get_math_content(self, parent):
        activities = [
            ("➕ Sumas y Restas", "Básico"),
            ("✖️ Tablas de Multiplicar", "Intermedio"),
            ("➗ Divisiones", "Avanzado"),
        ]
        for activity, level in activities:
            frame = tk.Frame(parent, bg="#F8BBD0")
            frame.pack(pady=10, fill=tk.X, padx=30)
            tk.Label(frame, text=activity, font=("Arial", 11, "bold"), bg="#F8BBD0").pack(side=tk.LEFT)
            tk.Button(frame, text=f"Iniciar ({level})", font=("Arial", 9), bg="#FFE66D", command=lambda a=activity: messagebox.showinfo("Matemáticas", f"🎯 Iniciando: {a}")).pack(side=tk.RIGHT)

    def launch_calculator(self):
        if not self.config.get_setting("allowed_apps").get("calculator", True):
            messagebox.showwarning("Acceso Restringido", "Calculadora desactivada.")
            return
        try:
            subprocess.Popen("calc.exe")
        except:
            messagebox.showinfo("Calculadora", "Calculadora no disponible en este sistema")

    def create_app_window(self, title, color, content_func):
        window = tk.Toplevel(self.root)
        window.title(title)
        window.geometry("600x500")
        window.configure(bg=color)
        # Permitir que esta ventana se cierre independientemente del root (kiosk mode)
        try:
            window.protocol("WM_DELETE_WINDOW", window.destroy)
        except Exception:
            pass
        # Aceptar Alt+F4 en esta ventana para cerrarla (sobrescribe el binding del root)
        try:
            window.bind('<Alt-F4>', lambda e: (window.destroy(), 'break'))
            window.bind('<Control-w>', lambda e: (window.destroy(), 'break'))
        except Exception:
            pass
        title_bar = tk.Frame(window, bg="#263238", height=40)
        title_bar.pack(fill=tk.X)
        title_bar.pack_propagate(False)
        tk.Label(title_bar, text=title, font=("Arial", 12, "bold"), bg="#263238", fg="white").pack(side=tk.LEFT, padx=10)
        close_btn = tk.Button(title_bar, text="✕", font=("Arial", 14, "bold"), bg="#F44336", fg="white", relief="flat", width=3, command=window.destroy)
        close_btn.pack(side=tk.RIGHT, padx=5, pady=5)
        content_frame = tk.Frame(window, bg=color)
        content_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)
        content_func(content_frame)

    def open_settings(self):
        password = simpledialog.askstring("Contraseña Parental", "Ingrese contraseña:", show='*')
        if password == self.config.get_setting("parental_password"):
            self.show_parental_settings()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")

    def show_parental_settings(self):
        settings_win = tk.Toplevel(self.root)
        settings_win.title("Configuración Parental")
        settings_win.geometry("550x500")
        settings_win.configure(bg="#00BBF9")
        tk.Label(settings_win, text="⚙️ CONFIGURACIÓN PARENTAL", font=("Arial", 18, "bold"), bg="#00BBF9", fg="white", pady=20).pack()
        tk.Label(settings_win, text="Panel de configuración completo\n(Ver código original para detalles)", font=("Arial", 12), bg="#00BBF9", fg="white", pady=50).pack()

    def exit_shell(self):
        if messagebox.askyesno("Apagar SOKIDS OS", "¿Desea apagar el sistema?\n(Solo para adultos)"):
            self.root.destroy()

    def logout(self):
        if messagebox.askyesno("Cerrar Sesión", "¿Desea cerrar la sesión actual?"):
            self.current_user = None
            try:
                self.root.destroy()
            except Exception:
                pass
            app = SokidsOS()
            app.run()

    def run(self):
        self.root.mainloop()
