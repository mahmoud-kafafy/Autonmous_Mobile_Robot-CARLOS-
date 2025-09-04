#!/usr/bin/env python3
import sys
import rospy
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton
from PyQt5.QtGui import QPixmap, QIcon, QPalette, QBrush  # Import QPalette and QBrush
from PyQt5.QtCore import *
from std_msgs.msg import String, Int16  # Import ROS String message type
from PyQt5.QtWidgets import *

from PyQt5 import QtCore, QtGui, QtWidgets



class Ui_QMainWindow(object):
    def setupUi(self, QMainWindow):
        QMainWindow.setObjectName("QMainWindow")
        QMainWindow.resize(1168, 827)
        QMainWindow.setStyleSheet("#QMainWindow\n"
                                  "{\n"
                                  "    background-color: white;\n"
                                  "}")

        # Create central widget
        self.centralwidget = QtWidgets.QWidget(QMainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Set background image
        self.central_widget = QtWidgets.QLabel(self.centralwidget)  # Use self.centralwidget as the parent
        self.central_widget.setGeometry(0, 0, 1168, 1000)
        pixmap = QPixmap('/home/mahmoudkafafy/catkin_ws_carlos7/src/gui/photos/background.png')
        self.central_widget.setPixmap(pixmap)
        self.central_widget.setScaledContents(True)


        # Create frame
        self.frame = QtWidgets.QFrame(self.centralwidget)
        self.frame.setGeometry(QtCore.QRect(234, 64, 700, 700))
        self.frame.setStyleSheet("QFrame\n"
                                  "{\n"
                                  "    background:rgba(0, 0, 0, 150);\n"
                                  "}")
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")

        # Create label
        self.label = QtWidgets.QLabel(self.frame)
        self.label.setGeometry(QtCore.QRect(70, 100, 581, 111))
        self.label.setStyleSheet("QLabel\n"
                                  "{\n"
                                  "    color:white;\n"
                                  "    font-family:century gothic;\n"
                                  "    font-size:50px;\n"
                                  "    border: none;\n"
                                  "}")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        self.label.setText("WELCOME TO CARLOS")

        # Create push button
        self.pushButton = QtWidgets.QPushButton(self.frame)
        self.pushButton.setGeometry(QtCore.QRect(180, 260, 341, 71))
        self.pushButton.setStyleSheet("QPushButton\n"
                                      "{\n"
                                      "    background:orange;\n"
                                      "    color:white;\n"
                                      "    border-radius:15px;\n"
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
        self.pushButton.setText("Printing Mode")

        # Create tool button
        self.toolButton = QtWidgets.QToolButton(self.centralwidget)
        self.toolButton.setGeometry(QtCore.QRect(490, 0, 151, 131))
        self.toolButton.setStyleSheet("QToolButton\n"
                                      "{\n"
                                      "    Background:orange;\n"
                                      "    border-radius:60px;\n"
                                      "}")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("/home/mahmoudkafafy/Downloads/photos-20240515T151702Z-001/photos/Carlos Logo for Black backgrounds.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.toolButton.setIcon(icon)
        self.toolButton.setIconSize(QtCore.QSize(150, 150))
        self.toolButton.setObjectName("toolButton")

        QMainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(QMainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1168, 20))
        self.menubar.setObjectName("menubar")
        QMainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(QMainWindow)
        self.statusbar.setObjectName("statusbar")
        QMainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(QMainWindow)
        QtCore.QMetaObject.connectSlotsByName(QMainWindow)
    def retranslateUi(self, QMainWindow):
        _translate = QtCore.QCoreApplication.translate
        QMainWindow.setWindowTitle(_translate("QMainWindow", "MainWindow"))
        self.label.setText(_translate("QMainWindow", "WELCOME TO CARLOS"))
        self.pushButton.setText(_translate("QMainWindow", "Printing Mode"))
        self.toolButton.setText(_translate("QMainWindow", "..."))

if __name__ == '__main__':
    # Initialize ROS node
    rospy.init_node('sensor_gui')
    app = QApplication(sys.argv)
    window = QMainWindow()
    ui = Ui_QMainWindow()
    ui.setupUi(window)
    window.show()
    sys.exit(app.exec_())
