from PySide6.QtWidgets import QDialog
from PySide6.QtCore import Signal
from view.SettingsDialog_ui import Ui_Dialog

class SettingsController(QDialog, Ui_Dialog):
    cambiado = Signal() # Señal personalizada requerida

    def __init__(self, service):
        super().__init__()
        self.service = service
        self.setupUi(self)

        # Cargar valores actuales en los combos
        self.cbIdioma.setCurrentText(self.service.app_state["idioma"])
        self.cbTema.setCurrentText(self.service.app_state["tema"])
        
        self.actualizar_textos()

        self.buttonBox.accepted.connect(self.guardar_cambios)
        self.buttonBox.rejected.connect(self.reject)

    def actualizar_textos(self):
        self.label.setText(self.service.get_texto("select_idioma"))
        self.label_2.setText(self.service.get_texto("select_tema"))

    def guardar_cambios(self):
        # Actualizamos el estado
        self.service.app_state["idioma"] = self.cbIdioma.currentText()
        self.service.app_state["tema"] = self.cbTema.currentText()
        
        # El método save() del servicio se encarga de:
        # 1. Guardar en JSON
        # 2. Aplicar el nuevo QSS automáticamente
        self.service.save()
        
        self.cambiado.emit() # Avisamos a la ventana principal
        self.accept()