import sys
from PySide6.QtWidgets import QApplication
from service.settings_service import SettingsService
from controller.login_controller import LoginController

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # El servicio carga JSON y aplica el tema automáticamente al iniciarse
    servicio = SettingsService()
    
    ventana = LoginController(servicio)
    ventana.show()
    
    sys.exit(app.exec())