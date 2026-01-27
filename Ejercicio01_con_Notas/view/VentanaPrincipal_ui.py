# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'VentanaPrincipal.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(798, 539)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label_usuario = QLabel(self.centralwidget)
        self.label_usuario.setObjectName(u"label_usuario")
        self.label_usuario.setGeometry(QRect(350, 40, 131, 51))
        self.btnSettings = QPushButton(self.centralwidget)
        self.btnSettings.setObjectName(u"btnSettings")
        self.btnSettings.setGeometry(QRect(310, 340, 101, 41))
        self.lbl_bienvenid = QLabel(self.centralwidget)
        self.lbl_bienvenid.setObjectName(u"lbl_bienvenid")
        self.lbl_bienvenid.setGeometry(QRect(260, 40, 91, 51))
        self.btnNotas = QPushButton(self.centralwidget)
        self.btnNotas.setObjectName(u"btnNotas")
        self.btnNotas.setGeometry(QRect(460, 340, 101, 41))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 798, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_usuario.setText("")
        self.btnSettings.setText(QCoreApplication.translate("MainWindow", u"Ajustes", None))
        self.lbl_bienvenid.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.btnNotas.setText(QCoreApplication.translate("MainWindow", u"Notas", None))
    # retranslateUi

