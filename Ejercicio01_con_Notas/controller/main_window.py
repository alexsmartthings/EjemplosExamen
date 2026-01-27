from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QLabel, QApplication, QPushButton
from PySide6.QtCore import Qt
from view.VentanaPrincipal_ui import Ui_MainWindow
from controller.settings_controller import SettingsController
from controller.notas_controller import NotasController


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, service):
        super().__init__()
        self.setupUi(self)
        self.service = service
        self.setWindowTitle("Ventana Principal")
        
        self.btnNotas.clicked.connect(self.abrir_notas)
        self.btnSettings.clicked.connect(self.abrir_ajustes)

        self.actualizar_ui()

    def actualizar_ui(self):
        # Usamos el método helper del servicio
        user = self.service.app_state["usuario"]
        titulo = self.service.get_texto("title").format(user=user)
        mensaje = self.service.get_texto("lbl_bienvenid")

        self.setWindowTitle(titulo)

        self.lbl_bienvenid.setText(mensaje) 
        self.label_usuario.setText(user)
        self.btnSettings.setText(self.service.get_texto("boton_configuracion"))
        self.btnNotas.setText(self.service.get_texto("boton_notas"))

    def abrir_ajustes(self):
        dialogo = SettingsController(self.service)
        # Al cerrar ajustes, actualizamos textos por si cambió el idioma
        dialogo.cambiado.connect(self.actualizar_ui)
        dialogo.exec()


    def abrir_notas(self):
        dialogo = NotasController(self.service)
        dialogo.exec()    