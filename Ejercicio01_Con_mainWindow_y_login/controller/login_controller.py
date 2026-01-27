from PySide6.QtWidgets import QMainWindow, QMessageBox
from view.LoginWindow_ui import Ui_MainWindow
from controller.settings_controller import SettingsController
from view.main_window import MainWindow

class LoginController(QMainWindow, Ui_MainWindow):
    def __init__(self, service):
        super().__init__()
        self.service = service # Guardamos el servicio vitaminado
        self.setupUi(self)

        self.btnLogin.clicked.connect(self.validar_login)
        
        self.actualizar_ui()
        self.nueva_ventana = None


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
        contra = self.inputPass.text().strip()
        
        if not usuario:
            # Uso directo del servicio para textos
            QMessageBox.warning(self, self.service.get_texto("error_titulo"), self.service.get_texto("msg_error"))
            
        else:
            if usuario == "alex" and contra == "1234":
                self.service.app_state["usuario"] = usuario
                self.service.save()

                # Instanciamos la nueva ventana pasándole el usuario
                self.nueva_ventana = MainWindow(self.service)
                self.nueva_ventana.show()
                
                # Cerramos la ventana de Login
                self.close()
            else:
                # --- LOGIN INCORRECTO ---
                QMessageBox.warning(self, self.service.get_texto("error_titulo"), self.service.get_texto("msg_error_usu"))