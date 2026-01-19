# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SummaryWindow.ui'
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_SummaryWindow(object):
    def setupUi(self, SummaryWindow):
        if not SummaryWindow.objectName():
            SummaryWindow.setObjectName(u"SummaryWindow")
        SummaryWindow.resize(400, 400)
        self.verticalLayout = QVBoxLayout(SummaryWindow)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.lblTituloResumen = QLabel(SummaryWindow)
        self.lblTituloResumen.setObjectName(u"lblTituloResumen")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.lblTituloResumen.setFont(font)
        self.lblTituloResumen.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.lblTituloResumen)

        self.formLayoutResumen = QFormLayout()
        self.formLayoutResumen.setObjectName(u"formLayoutResumen")
        self.staticMaterial = QLabel(SummaryWindow)
        self.staticMaterial.setObjectName(u"staticMaterial")
        font1 = QFont()
        font1.setBold(True)
        self.staticMaterial.setFont(font1)

        self.formLayoutResumen.setWidget(0, QFormLayout.ItemRole.LabelRole, self.staticMaterial)

        self.lblValMaterial = QLabel(SummaryWindow)
        self.lblValMaterial.setObjectName(u"lblValMaterial")

        self.formLayoutResumen.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lblValMaterial)

        self.staticCantidad = QLabel(SummaryWindow)
        self.staticCantidad.setObjectName(u"staticCantidad")
        self.staticCantidad.setFont(font1)

        self.formLayoutResumen.setWidget(1, QFormLayout.ItemRole.LabelRole, self.staticCantidad)

        self.lblValCantidad = QLabel(SummaryWindow)
        self.lblValCantidad.setObjectName(u"lblValCantidad")

        self.formLayoutResumen.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lblValCantidad)

        self.staticDestino = QLabel(SummaryWindow)
        self.staticDestino.setObjectName(u"staticDestino")
        self.staticDestino.setFont(font1)

        self.formLayoutResumen.setWidget(2, QFormLayout.ItemRole.LabelRole, self.staticDestino)

        self.lblValDestino = QLabel(SummaryWindow)
        self.lblValDestino.setObjectName(u"lblValDestino")

        self.formLayoutResumen.setWidget(2, QFormLayout.ItemRole.FieldRole, self.lblValDestino)

        self.staticFecha = QLabel(SummaryWindow)
        self.staticFecha.setObjectName(u"staticFecha")
        self.staticFecha.setFont(font1)

        self.formLayoutResumen.setWidget(3, QFormLayout.ItemRole.LabelRole, self.staticFecha)

        self.lblValFecha = QLabel(SummaryWindow)
        self.lblValFecha.setObjectName(u"lblValFecha")

        self.formLayoutResumen.setWidget(3, QFormLayout.ItemRole.FieldRole, self.lblValFecha)

        self.staticEstado = QLabel(SummaryWindow)
        self.staticEstado.setObjectName(u"staticEstado")
        self.staticEstado.setFont(font1)

        self.formLayoutResumen.setWidget(4, QFormLayout.ItemRole.LabelRole, self.staticEstado)

        self.lblValEstado = QLabel(SummaryWindow)
        self.lblValEstado.setObjectName(u"lblValEstado")

        self.formLayoutResumen.setWidget(4, QFormLayout.ItemRole.FieldRole, self.lblValEstado)

        self.staticInventario = QLabel(SummaryWindow)
        self.staticInventario.setObjectName(u"staticInventario")
        self.staticInventario.setFont(font1)

        self.formLayoutResumen.setWidget(5, QFormLayout.ItemRole.LabelRole, self.staticInventario)

        self.lblValInventario = QLabel(SummaryWindow)
        self.lblValInventario.setObjectName(u"lblValInventario")

        self.formLayoutResumen.setWidget(5, QFormLayout.ItemRole.FieldRole, self.lblValInventario)

        self.staticMantenimiento = QLabel(SummaryWindow)
        self.staticMantenimiento.setObjectName(u"staticMantenimiento")
        self.staticMantenimiento.setFont(font1)

        self.formLayoutResumen.setWidget(6, QFormLayout.ItemRole.LabelRole, self.staticMantenimiento)

        self.lblValMantenimiento = QLabel(SummaryWindow)
        self.lblValMantenimiento.setObjectName(u"lblValMantenimiento")

        self.formLayoutResumen.setWidget(6, QFormLayout.ItemRole.FieldRole, self.lblValMantenimiento)


        self.verticalLayout.addLayout(self.formLayoutResumen)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btnVolver = QPushButton(SummaryWindow)
        self.btnVolver.setObjectName(u"btnVolver")

        self.horizontalLayout.addWidget(self.btnVolver)

        self.btnCerrarTodo = QPushButton(SummaryWindow)
        self.btnCerrarTodo.setObjectName(u"btnCerrarTodo")

        self.horizontalLayout.addWidget(self.btnCerrarTodo)


        self.verticalLayout.addLayout(self.horizontalLayout)


        self.retranslateUi(SummaryWindow)

        QMetaObject.connectSlotsByName(SummaryWindow)
    # setupUi

    def retranslateUi(self, SummaryWindow):
        SummaryWindow.setWindowTitle(QCoreApplication.translate("SummaryWindow", u"Resumen del Inventario", None))
        self.lblTituloResumen.setText(QCoreApplication.translate("SummaryWindow", u"Resumen de Datos", None))
        self.staticMaterial.setText(QCoreApplication.translate("SummaryWindow", u"Material:", None))
        self.lblValMaterial.setText(QCoreApplication.translate("SummaryWindow", u"...", None))
        self.staticCantidad.setText(QCoreApplication.translate("SummaryWindow", u"Cantidad:", None))
        self.lblValCantidad.setText(QCoreApplication.translate("SummaryWindow", u"...", None))
        self.staticDestino.setText(QCoreApplication.translate("SummaryWindow", u"Destino:", None))
        self.lblValDestino.setText(QCoreApplication.translate("SummaryWindow", u"...", None))
        self.staticFecha.setText(QCoreApplication.translate("SummaryWindow", u"Fecha de recepci\u00f3n:", None))
        self.lblValFecha.setText(QCoreApplication.translate("SummaryWindow", u"...", None))
        self.staticEstado.setText(QCoreApplication.translate("SummaryWindow", u"Estado:", None))
        self.lblValEstado.setText(QCoreApplication.translate("SummaryWindow", u"...", None))
        self.staticInventario.setText(QCoreApplication.translate("SummaryWindow", u"N\u00ba Inventario:", None))
        self.lblValInventario.setText(QCoreApplication.translate("SummaryWindow", u"...", None))
        self.staticMantenimiento.setText(QCoreApplication.translate("SummaryWindow", u"Mantenimiento:", None))
        self.lblValMantenimiento.setText(QCoreApplication.translate("SummaryWindow", u"...", None))
        self.btnVolver.setText(QCoreApplication.translate("SummaryWindow", u"Volver al formulario", None))
        self.btnCerrarTodo.setText(QCoreApplication.translate("SummaryWindow", u"Cerrar", None))
    # retranslateUi

