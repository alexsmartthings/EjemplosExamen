# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FormWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDateEdit,
    QFormLayout, QFrame, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QSpinBox, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_FormWindow(object):
    def setupUi(self, FormWindow):
        if not FormWindow.objectName():
            FormWindow.setObjectName(u"FormWindow")
        FormWindow.resize(500, 600)
        self.centralwidget = QWidget(FormWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.labelTitulo = QLabel(self.centralwidget)
        self.labelTitulo.setObjectName(u"labelTitulo")
        font = QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.labelTitulo.setFont(font)
        self.labelTitulo.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.labelTitulo)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.labelNombre = QLabel(self.centralwidget)
        self.labelNombre.setObjectName(u"labelNombre")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelNombre)

        self.inputNombre = QLineEdit(self.centralwidget)
        self.inputNombre.setObjectName(u"inputNombre")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.inputNombre)

        self.labelCantidad = QLabel(self.centralwidget)
        self.labelCantidad.setObjectName(u"labelCantidad")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelCantidad)

        self.spinCantidad = QSpinBox(self.centralwidget)
        self.spinCantidad.setObjectName(u"spinCantidad")
        self.spinCantidad.setMinimum(0)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.spinCantidad)

        self.labelAula = QLabel(self.centralwidget)
        self.labelAula.setObjectName(u"labelAula")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelAula)

        self.comboAula = QComboBox(self.centralwidget)
        self.comboAula.addItem("")
        self.comboAula.addItem("")
        self.comboAula.addItem("")
        self.comboAula.setObjectName(u"comboAula")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.comboAula)

        self.labelFecha = QLabel(self.centralwidget)
        self.labelFecha.setObjectName(u"labelFecha")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelFecha)

        self.dateRecepcion = QDateEdit(self.centralwidget)
        self.dateRecepcion.setObjectName(u"dateRecepcion")
        self.dateRecepcion.setCalendarPopup(True)
        self.dateRecepcion.setDate(QDate(2024, 1, 1))

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.dateRecepcion)

        self.labelEstado = QLabel(self.centralwidget)
        self.labelEstado.setObjectName(u"labelEstado")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.labelEstado)

        self.comboEstado = QComboBox(self.centralwidget)
        self.comboEstado.addItem("")
        self.comboEstado.addItem("")
        self.comboEstado.addItem("")
        self.comboEstado.setObjectName(u"comboEstado")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.comboEstado)

        self.labelInventario = QLabel(self.centralwidget)
        self.labelInventario.setObjectName(u"labelInventario")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.labelInventario)

        self.inputInventario = QLineEdit(self.centralwidget)
        self.inputInventario.setObjectName(u"inputInventario")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.inputInventario)

        self.checkMantenimiento = QCheckBox(self.centralwidget)
        self.checkMantenimiento.setObjectName(u"checkMantenimiento")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.checkMantenimiento)


        self.verticalLayout.addLayout(self.formLayout)

        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btnPrevisualizar = QPushButton(self.centralwidget)
        self.btnPrevisualizar.setObjectName(u"btnPrevisualizar")

        self.horizontalLayout.addWidget(self.btnPrevisualizar)

        self.btnGuardar = QPushButton(self.centralwidget)
        self.btnGuardar.setObjectName(u"btnGuardar")

        self.horizontalLayout.addWidget(self.btnGuardar)


        self.verticalLayout.addLayout(self.horizontalLayout)

        FormWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(FormWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 500, 22))
        FormWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(FormWindow)
        self.statusbar.setObjectName(u"statusbar")
        FormWindow.setStatusBar(self.statusbar)

        self.retranslateUi(FormWindow)

        QMetaObject.connectSlotsByName(FormWindow)
    # setupUi

    def retranslateUi(self, FormWindow):
        FormWindow.setWindowTitle(QCoreApplication.translate("FormWindow", u"Gesti\u00f3n de Inventario", None))
        self.labelTitulo.setText(QCoreApplication.translate("FormWindow", u"Registro de Material", None))
        self.labelNombre.setText(QCoreApplication.translate("FormWindow", u"Nombre del material:", None))
        self.labelCantidad.setText(QCoreApplication.translate("FormWindow", u"Cantidad:", None))
        self.labelAula.setText(QCoreApplication.translate("FormWindow", u"Aula de destino:", None))
        self.comboAula.setItemText(0, QCoreApplication.translate("FormWindow", u"Ateca", None))
        self.comboAula.setItemText(1, QCoreApplication.translate("FormWindow", u"Inform\u00e1tica", None))
        self.comboAula.setItemText(2, QCoreApplication.translate("FormWindow", u"Laboratorio", None))

        self.labelFecha.setText(QCoreApplication.translate("FormWindow", u"Fecha de recepci\u00f3n:", None))
        self.labelEstado.setText(QCoreApplication.translate("FormWindow", u"Estado del material:", None))
        self.comboEstado.setItemText(0, QCoreApplication.translate("FormWindow", u"Nuevo", None))
        self.comboEstado.setItemText(1, QCoreApplication.translate("FormWindow", u"Revisado", None))
        self.comboEstado.setItemText(2, QCoreApplication.translate("FormWindow", u"Averiado", None))

        self.labelInventario.setText(QCoreApplication.translate("FormWindow", u"N\u00famero de inventario:", None))
        self.checkMantenimiento.setText(QCoreApplication.translate("FormWindow", u"\u00bfRequiere mantenimiento peri\u00f3dico?", None))
        self.btnPrevisualizar.setText(QCoreApplication.translate("FormWindow", u"Previsualizar", None))
        self.btnGuardar.setText(QCoreApplication.translate("FormWindow", u"Guardar y ver resumen", None))
    # retranslateUi

