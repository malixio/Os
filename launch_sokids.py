"""
Runner para SOKIDS OS.
Ahora que la lógica principal (SokidsOS) está dentro de `src.sokids_os`, este archivo arranca la aplicación.
"""
import sys
import codecs
sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer)

from src.sokids_os import SokidsOS


if __name__ == "__main__":
    print("Iniciando SOKIDS OS...")
    os_app = SokidsOS()
    os_app.run()