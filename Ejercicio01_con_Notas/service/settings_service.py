import os
import json
from PySide6.QtWidgets import QApplication
from traducciones import TRADUCCION # Asumiendo que mantienes el archivo de datos

class SettingsService:
    def __init__(self):
        # Rutas base
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.archivo_json = os.path.join(base_dir, "data", "settings.json")
        self.dir_estilos = os.path.join(base_dir, "style")

        # Estado inicial por defecto
        self.app_state = {
            "idioma": "Español",
            "tema": "Claro",
            "usuario": "",
            "nota": ""
        }
        
        # Cargar datos y aplicar tema inicial
        self.load()
        self.aplicar_tema()

    def load(self):
        if os.path.exists(self.archivo_json):
            try:
                with open(self.archivo_json, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.app_state.update(data)
            except Exception as e:
                print(f"Error cargando JSON: {e}")

    def save(self):
        # Guardamos el JSON
        try:
            with open(self.archivo_json, "w", encoding="utf-8") as f:
                json.dump(self.app_state, f, indent=4)
        except Exception as e:
            print(f"Error guardando JSON: {e}")
        
        # IMPORTANTE: Al guardar, reaplicamos el tema por si cambió
        self.aplicar_tema()

    def aplicar_tema(self):
        tema = self.app_state["tema"].lower() # "Claro" -> "claro"
        ruta_qss = os.path.join(self.dir_estilos, f"{tema}.qss")
        
        try:
            with open(ruta_qss, "r", encoding="utf-8") as f:
                qss = f.read()
                # Obtenemos la instancia global de la app y aplicamos estilo
                if QApplication.instance():
                    QApplication.instance().setStyleSheet(qss)
        except Exception as e:
            print(f"No se pudo cargar el estilo {tema}: {e}")

    def get_texto(self, clave):
        """ Método helper para simplificar traducciones en los controladores """
        idioma = self.app_state["idioma"]
        # Busca en el idioma, si no está usa Español, si no devuelve la clave
        diccionario_idioma = TRADUCCION.get(idioma, TRADUCCION["Español"])
        return diccionario_idioma.get(clave, clave)