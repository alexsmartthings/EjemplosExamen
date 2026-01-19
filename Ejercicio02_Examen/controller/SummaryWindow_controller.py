import sys
from PySide6.QtWidgets import QWidget, QApplication
from view.SummaryWindow_ui import Ui_SummaryWindow

class SummaryWindowC(QWidget, Ui_SummaryWindow):
    def __init__(self, datos):
        super().__init__()
        self.setupUi(self)

        self.lblValMaterial.setText(datos["nombre"])
        self.lblValCantidad.setText(str(datos["cantidad"]))
        self.lblValDestino.setText(datos["aula"])
        self.lblValEstado.setText(datos["estado"])
        self.lblValFecha.setText(datos["fecha"])
        self.lblValInventario.setText(datos["inventario"])
        self.lblValMantenimiento.setText(datos["mantenimiento"])


        self.btnCerrarTodo.clicked.connect(QApplication.instance().quit)
        self.btnVolver.clicked.connect(self.close)

    

