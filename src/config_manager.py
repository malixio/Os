"""
SOKIDS - Gestor de Configuración
Maneja la configuración persistente de la aplicación
"""

import json
import os

class ConfigManager:
    def __init__(self, config_file="data/sokids_config.json"):
        self.config_file = config_file
        self.default_config = {
            "daily_time_limit": 60,
            "allowed_start_time": "07:00",
            "allowed_end_time": "21:00",
            "allowed_apps": {
                "paint": True,
                "calculator": True,
                "browser": True,
                "games": True,
                "library": True,
                "math": True
            },
            "parental_password": "sokids123",
            "theme": "primary",
            "language": "es"
        }
        self.config = self.load_config()
    
    def load_config(self):
        """Cargar configuración desde archivo o crear una nueva"""
        try:
            # Crear directorio si no existe
            os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
            
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return self.default_config
        except Exception as e:
            print(f"Error cargando configuración: {e}")
            return self.default_config
    
    def save_config(self):
        """Guardar configuración en archivo"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4)
            return True
        except Exception as e:
            print(f"Error guardando configuración: {e}")
            return False
    
    def get_setting(self, key):
        """Obtener un valor de configuración"""
        return self.config.get(key, self.default_config.get(key))
    
    def update_setting(self, key, value):
        """Actualizar un valor de configuración"""
        self.config[key] = value
        return self.save_config()
    
    def update_app_permission(self, app_name, allowed):
        """Actualizar permiso de una aplicación"""
        if "allowed_apps" not in self.config:
            self.config["allowed_apps"] = self.default_config["allowed_apps"]
        self.config["allowed_apps"][app_name] = allowed
        return self.save_config()