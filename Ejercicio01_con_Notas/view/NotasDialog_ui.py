# -*- coding: utf-8 -*-
from PySide6.QtCore import (QCoreApplication, QRect, QSize, QMetaObject)
from PySide6.QtWidgets import (QDialog, QDialogButtonBox, QLabel, QTextEdit, QVBoxLayout)

class Ui_NotasDialog(object):
    def setupUi(self, NotasDialog):
        if not NotasDialog.objectName():
            NotasDialog.setObjectName(u"NotasDialog")
        NotasDialog.resize(420, 320)
        NotasDialog.setMinimumSize(QSize(420, 320))
        self.verticalLayout = QVBoxLayout(NotasDialog)
        self.verticalLayout.setSpacing(8)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(12, 12, 12, 12)
        
        self.lblNotesTitle = QLabel(NotasDialog)
        self.lblNotesTitle.setObjectName(u"lblNotesTitle")
        self.verticalLayout.addWidget(self.lblNotesTitle)

        self.teNotes = QTextEdit(NotasDialog)
        self.teNotes.setObjectName(u"teNotes")
        self.teNotes.setAcceptRichText(False)
        self.verticalLayout.addWidget(self.teNotes)

        self.buttonBox = QDialogButtonBox(NotasDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)
        self.verticalLayout.addWidget(self.buttonBox)

        self.retranslateUi(NotasDialog)
        QMetaObject.connectSlotsByName(NotasDialog)

    def retranslateUi(self, NotasDialog):
        # Estos textos iniciales se sobrescribirán con el controlador
        NotasDialog.setWindowTitle(QCoreApplication.translate("NotasDialog", u"Notas", None))
        self.lblNotesTitle.setText(QCoreApplication.translate("NotasDialog", u"Escribe:", None))