from PySide6.QtWidgets import QMainWindow, QMessageBox
from view.FormWindow_ui import Ui_FormWindow
from controller.SummaryWindow_controller import SummaryWindowC

class FormWindowC(QMainWindow, Ui_FormWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.btnGuardar.clicked.connect(self.validar_datos)

    def validar_datos(self):
        if not self.inputNombre.text().strip():
            QMessageBox.warning(self,"Error", "No puede estar vacio")
            return
        if self.spinCantidad.value() < 1:
            QMessageBox.warning(self,"Error", "La cantidad debe ser al menos 1")
            return
        if len(self.inputInventario.text()) < 3:
            QMessageBox.warning(self,"Error", "La longitud debe ser mayor a 3")
            return 
                  
        datos = {
            "nombre": self.inputNombre.text(),
            "cantidad": self.spinCantidad.value(),
            "aula": self.comboAula.currentText(),
            "fecha": self.dateRecepcion.date().toString("dd/MM/yyyy"), # Formato legible
            "mantenimiento": "Sí" if self.checkMantenimiento.isChecked() else "No",
            "estado": self.comboEstado.currentText(),
            "inventario": self.inputInventario.text(),            
        }

        self.ventana_resumen = SummaryWindowC(datos)
        self.ventana_resumen.show()