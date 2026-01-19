from PySide6.QtWidgets import QMainWindow, QMessageBox
from view.LoginWindow_ui import Ui_MainWindow
from controller.settings_controller import SettingsController

class LoginController(QMainWindow, Ui_MainWindow):
    def __init__(self, service):
        super().__init__()
        self.service = service # Guardamos el servicio vitaminado
        self.setupUi(self)

        self.btnLogin.clicked.connect(self.validar_login)
        self.btnSettings.clicked.connect(self.abrir_ajustes)
        
        self.actualizar_ui()

    def actualizar_ui(self):
        # Usamos el método helper del servicio
        user = self.service.app_state["usuario"]
        titulo = self.service.get_texto("title").format(user=user)
        self.setWindowTitle(titulo)

        self.lblUser.setText(self.service.get_texto("user_lbl"))
        self.lblPass.setText(self.service.get_texto("pass_lbl"))
        self.btnLogin.setText(self.service.get_texto("boton_validar"))
        self.btnSettings.setText(self.service.get_texto("boton_configuracion"))

    def validar_login(self):
        usuario = self.inputUser.text().strip()
        
        if not usuario:
            # Uso directo del servicio para textos
            QMessageBox.warning(self, 
                                self.service.get_texto("error_titulo"), 
                                self.service.get_texto("msg_error"))
        else:
            self.service.app_state["usuario"] = usuario
            self.service.save() # Esto guarda JSON
            self.actualizar_ui()

    def abrir_ajustes(self):
        dialogo = SettingsController(self.service)
        # Al cerrar ajustes, actualizamos textos por si cambió el idioma
        dialogo.cambiado.connect(self.actualizar_ui)
        dialogo.exec()