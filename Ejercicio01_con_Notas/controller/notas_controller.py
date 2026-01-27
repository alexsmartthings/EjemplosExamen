from PySide6.QtWidgets import QDialog, QDialogButtonBox
from view.NotasDialog_ui import Ui_NotasDialog

class NotasController(QDialog, Ui_NotasDialog):
    def __init__(self, service):
        super().__init__()
        self.setupUi(self)
        self.service = service

        self.actualizar_ui()

        nota_guardada = self.service.app_state.get("nota", "")
        self.teNotes.setPlainText(nota_guardada)


        self.buttonBox.accepted.connect(self.guardar)
        self.buttonBox.rejected.connect(self.reject)



    def actualizar_ui(self):
        titulo = self.service.get_texto("notas_titulo")
        etiqueta = self.service.get_texto("notas_label")
        btn_aceptar = self.service.get_texto("boton_aceptar") # O como lo tengas nombrado
        btn_cancelar = self.service.get_texto("boton_cancelar")

        # Si las claves no existen, ponemos texto por defecto para que no falle
        self.setWindowTitle(titulo if titulo else "Notas Rápidas")
        self.lblNotesTitle.setText(etiqueta if etiqueta else "Escribe tus notas:")

        # Traducir botones estándar
        self.buttonBox.button(QDialogButtonBox.Ok).setText(btn_aceptar if btn_aceptar else "Aceptar")
        self.buttonBox.button(QDialogButtonBox.Cancel).setText(btn_cancelar if btn_cancelar else "Cancelar")

    def guardar(self):
        texto = self.teNotes.toPlainText().strip()
        self.service.app_state["nota"] = texto
        self.accept()

