import sys
from PySide6.QtWidgets import QApplication
from controller.FormWindow_controller import FormWindowC

if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = FormWindowC()
    ventana.show()

    sys.exit(app.exec())