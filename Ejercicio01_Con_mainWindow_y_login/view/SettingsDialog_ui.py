# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'SettingsDialog.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QLabel, QSizePolicy, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(400, 300)
        self.buttonBox = QDialogButtonBox(Dialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setGeometry(QRect(30, 240, 341, 32))
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)
        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(60, 40, 61, 16))
        self.label_2 = QLabel(Dialog)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 80, 49, 16))
        self.cbIdioma = QComboBox(Dialog)
        self.cbIdioma.addItem("")
        self.cbIdioma.addItem("")
        self.cbIdioma.setObjectName(u"cbIdioma")
        self.cbIdioma.setGeometry(QRect(120, 40, 86, 26))
        self.cbTema = QComboBox(Dialog)
        self.cbTema.addItem("")
        self.cbTema.addItem("")
        self.cbTema.addItem("")
        self.cbTema.setObjectName(u"cbTema")
        self.cbTema.setGeometry(QRect(120, 80, 86, 26))

        self.retranslateUi(Dialog)
        self.buttonBox.accepted.connect(Dialog.accept)
        self.buttonBox.rejected.connect(Dialog.reject)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Idioma:", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"Tema: ", None))
        self.cbIdioma.setItemText(0, QCoreApplication.translate("Dialog", u"Espa\u00f1ol", None))
        self.cbIdioma.setItemText(1, QCoreApplication.translate("Dialog", u"Ingl\u00e9s", None))

        self.cbTema.setItemText(0, QCoreApplication.translate("Dialog", u"Claro", None))
        self.cbTema.setItemText(1, QCoreApplication.translate("Dialog", u"Oscuro", None))
        self.cbTema.setItemText(2, QCoreApplication.translate("Dialog", u"Azul", None))

    # retranslateUi

