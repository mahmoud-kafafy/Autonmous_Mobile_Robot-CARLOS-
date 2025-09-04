# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'mahmoud_map.ui'
#
# Created by: PyQt5 UI code generator 5.14.1
#
# WARNING! All changes made in this file will be lost!


from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.setEnabled(True)
        Dialog.resize(1168, 827)
        self.pushButton_5 = QtWidgets.QPushButton(Dialog)
        self.pushButton_5.setGeometry(QtCore.QRect(160, 720, 791, 81))
        self.pushButton_5.setStyleSheet("QPushButton\n"
"{\n"
"    border-radius:20px;\n"
"    font-family:century gothic;\n"
"    font-size:24px;\n"
"    font-weight: bold;\n"
"    background: darkgrey;\n"
"    color:black;\n"
"\n"
"}\n"
"\n"
"QPushButton:hover\n"
"{\n"
"    background: black;\n"
"    color:orange;\n"
"}\n"
"")
        self.pushButton_5.setObjectName("pushButton_5")
        self.Generatemap = QtWidgets.QPushButton(Dialog)
        self.Generatemap.setGeometry(QtCore.QRect(340, 540, 391, 61))
        self.Generatemap.setStyleSheet("QPushButton\n"
"{\n"
"    background: transparent;\n"
"    color:orange;\n"
"    border-radius:20px;\n"
"    font-family:century gothic;\n"
"    font-size:24px;\n"
"    font-weight: bold;\n"
"\n"
"}\n"
"\n"
"QPushButton:hover\n"
"{\n"
"    background:orange;\n"
"    color:white;\n"
"}\n"
"")
        self.Generatemap.setObjectName("Generatemap")
        self.commandLinkButton = QtWidgets.QCommandLinkButton(Dialog)
        self.commandLinkButton.setGeometry(QtCore.QRect(400, 610, 261, 41))
        self.commandLinkButton.setObjectName("commandLinkButton")
        self.StartMap = QtWidgets.QPushButton(Dialog)
        self.StartMap.setGeometry(QtCore.QRect(390, 30, 331, 101))
        self.StartMap.setStyleSheet("QPushButton\n"
"{\n"
"    background:grey;\n"
"    color:orange;\n"
"    border-radius:20px;\n"
"    font-family:century gothic;\n"
"    font-size:30px;\n"
"    font-weight: bold;\n"
"\n"
"}\n"
"\n"
"QPushButton:hover\n"
"{\n"
"    background:orange;\n"
"    color:white;\n"
"}\n"
"")
        self.StartMap.setObjectName("StartMap")
        self.mapphoto = QtWidgets.QLabel(Dialog)
        self.mapphoto.setGeometry(QtCore.QRect(60, 190, 461, 291))
        self.mapphoto.setText("")
        self.mapphoto.setPixmap(QtGui.QPixmap("../photos/1055446.png"))
        self.mapphoto.setObjectName("mapphoto")
        self.frame = QtWidgets.QFrame(Dialog)
        self.frame.setGeometry(QtCore.QRect(630, 170, 481, 331))
        self.frame.setStyleSheet("QFrame {\n"
"    background: rgba(0, 0, 0, 100); /* RGB color with alpha (100/255) */\n"
"    border-radius:50px;\n"
"\n"
"}\n"
"")
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.pushButton_3 = QtWidgets.QPushButton(self.frame)
        self.pushButton_3.setGeometry(QtCore.QRect(300, 130, 150, 80))
        self.pushButton_3.setStyleSheet("QPushButton\n"
"{\n"
"    background:orange;\n"
"    color:white;\n"
"    border-radius:20px;\n"
"    font-family:century gothic;\n"
"    font-size:24px;\n"
"}\n"
"\n"
"QPushButton:hover\n"
"{\n"
"    background:white;\n"
"    color:orange;\n"
"}\n"
"")
        self.pushButton_3.setObjectName("pushButton_3")
        self.pushButton_2 = QtWidgets.QPushButton(self.frame)
        self.pushButton_2.setGeometry(QtCore.QRect(20, 130, 150, 80))
        self.pushButton_2.setStyleSheet("QPushButton\n"
"{\n"
"    background:orange;\n"
"    color:white;\n"
"    border-radius:20px;\n"
"    font-family:century gothic;\n"
"    font-size:24px;\n"
"}\n"
"\n"
"QPushButton:hover\n"
"{\n"
"    background:white;\n"
"    color:orange;\n"
"}\n"
"")
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton = QtWidgets.QPushButton(self.frame)
        self.pushButton.setGeometry(QtCore.QRect(150, 30, 171, 80))
        self.pushButton.setStyleSheet("QPushButton\n"
"{\n"
"    background:orange;\n"
"    color:white;\n"
"    border-radius:20px;\n"
"    font-family:century gothic;\n"
"    font-size:24px;\n"
"}\n"
"\n"
"QPushButton:hover\n"
"{\n"
"    background:white;\n"
"    color:orange;\n"
"}\n"
"")
        self.pushButton.setObjectName("pushButton")
        self.pushButton_4 = QtWidgets.QPushButton(self.frame)
        self.pushButton_4.setGeometry(QtCore.QRect(150, 230, 181, 80))
        self.pushButton_4.setStyleSheet("QPushButton\n"
"{\n"
"    background:orange;\n"
"    color:white;\n"
"    border-radius:20px;\n"
"    font-family:century gothic;\n"
"    font-size:24px;\n"
"}\n"
"\n"
"QPushButton:hover\n"
"{\n"
"    background:white;\n"
"    color:orange;\n"
"}\n"
"")
        self.pushButton_4.setObjectName("pushButton_4")
        self.label = QtWidgets.QLabel(Dialog)
        self.label.setGeometry(QtCore.QRect(790, 140, 141, 21))
        font = QtGui.QFont()
        font.setFamily("Liberation Sans")
        font.setPointSize(14)
        font.setItalic(True)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.viewmap = QtWidgets.QPushButton(Dialog)
        self.viewmap.setGeometry(QtCore.QRect(340, 620, 391, 61))
        self.viewmap.setStyleSheet("QPushButton\n"
"{\n"
"    background: transparent;\n"
"    color:orange;\n"
"    border-radius:20px;\n"
"    font-family:century gothic;\n"
"    font-size:24px;\n"
"    font-weight: bold;\n"
"\n"
"}\n"
"\n"
"QPushButton:hover\n"
"{\n"
"    background:orange;\n"
"    color:white;\n"
"}\n"
"")
        self.viewmap.setObjectName("viewmap")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.pushButton_5.setText(_translate("Dialog", "Back to Main Window"))
        self.Generatemap.setText(_translate("Dialog", "Generate Map"))
        self.commandLinkButton.setText(_translate("Dialog", "View Map"))
        self.StartMap.setText(_translate("Dialog", "Start Mapping "))
        self.pushButton_3.setText(_translate("Dialog", "Right"))
        self.pushButton_2.setText(_translate("Dialog", "Left"))
        self.pushButton.setText(_translate("Dialog", "Forward"))
        self.pushButton_4.setText(_translate("Dialog", "Backward"))
        self.label.setText(_translate("Dialog", "Manuel Control"))
        self.viewmap.setText(_translate("Dialog", "View Map"))
