import json
from pathlib import Path
from typing import List, Dict

from src.config_manager import ConfigManager


class UserStore:
    """Módulo simple para centralizar carga/guardado de usuarios.

    Mantiene la misma ruta relativa que el código original: 'data/users.json'.
    No crea usuarios por defecto; si el archivo no existe o está vacío, devuelve lista vacía.
    """

    USERS_PATH = Path('data') / 'users.json'

    @classmethod
    def _ensure_dir(cls):
        cls.USERS_PATH.parent.mkdir(parents=True, exist_ok=True)

    @classmethod
    def load_users(cls) -> List[Dict]:
        cls._ensure_dir()
        users = []
        try:
            if cls.USERS_PATH.exists():
                content = cls.USERS_PATH.read_text(encoding='utf-8').strip()
                if content:
                    try:
                        users = json.loads(content)
                    except json.JSONDecodeError:
                        users = []
                else:
                    users = []
            else:
                users = []
        except Exception:
            users = []

        # No crear usuarios por defecto: devolver lista vacía si no hay datos

        return users

    @classmethod
    def save_users(cls, users: List[Dict]):
        cls._ensure_dir()
        with open(cls.USERS_PATH, 'w', encoding='utf-8') as f:
            json.dump(users, f, indent=4, ensure_ascii=False)

    @classmethod
    def add_user(cls, user: Dict):
        users = cls.load_users()
        if any(u.get('name') == user.get('name') for u in users):
            raise ValueError('user_exists')
        users.append(user)
        cls.save_users(users)

    @classmethod
    def user_exists(cls, name: str) -> bool:
        users = cls.load_users()
        return any(u.get('name') == name for u in users)
