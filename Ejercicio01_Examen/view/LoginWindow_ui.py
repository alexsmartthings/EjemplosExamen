# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'LoginWindow.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(373, 238)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.lblUser = QLabel(self.centralwidget)
        self.lblUser.setObjectName(u"lblUser")
        self.lblUser.setGeometry(QRect(70, 40, 49, 16))
        self.lblPass = QLabel(self.centralwidget)
        self.lblPass.setObjectName(u"lblPass")
        self.lblPass.setGeometry(QRect(58, 70, 61, 20))
        self.inputUser = QLineEdit(self.centralwidget)
        self.inputUser.setObjectName(u"inputUser")
        self.inputUser.setGeometry(QRect(130, 40, 113, 22))
        self.inputPass = QLineEdit(self.centralwidget)
        self.inputPass.setObjectName(u"inputPass")
        self.inputPass.setGeometry(QRect(130, 70, 113, 22))
        self.btnLogin = QPushButton(self.centralwidget)
        self.btnLogin.setObjectName(u"btnLogin")
        self.btnLogin.setGeometry(QRect(140, 110, 81, 26))
        self.btnSettings = QPushButton(self.centralwidget)
        self.btnSettings.setObjectName(u"btnSettings")
        self.btnSettings.setGeometry(QRect(280, 10, 81, 26))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 373, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.lblUser.setText(QCoreApplication.translate("MainWindow", u"Usuario:", None))
        self.lblPass.setText(QCoreApplication.translate("MainWindow", u"Contrase\u00f1a:", None))
        self.btnLogin.setText(QCoreApplication.translate("MainWindow", u"Entrar", None))
        self.btnSettings.setText(QCoreApplication.translate("MainWindow", u"Ajustes", None))
    # retranslateUi

