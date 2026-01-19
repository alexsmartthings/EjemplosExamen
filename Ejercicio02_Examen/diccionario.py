datos = {
    "nombre": self.inputNombre.text(),
    "cantidad": self.spinCantidad.value(),
    "aula": self.comboAula.currentText(),
    "fecha": self.dateRecepcion.date().toString("dd/MM/yyyy"), # Formato legible
    "mantenimiento": "Sí" if self.checkMantenimiento.isChecked() else "No"
    # ... resto de campos
}