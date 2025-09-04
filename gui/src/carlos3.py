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

        # Set background image
        QMainWindow.setStyleSheet("#QMainWindow\n"
                                  "{\n"
                                  "    background:url(:/images/background.png);\n"
                                  "}")

        # Get the size of the screen
        screen_resolution = QApplication.desktop().screenGeometry()
        screen_width, screen_height = screen_resolution.width(), screen_resolution.height()

        # Calculate the position of the central widget to center it
        central_widget_width, central_widget_height = 1168, 827  # Size of the central widget
        central_widget_x = (screen_width - central_widget_width) // 2
        central_widget_y = (screen_height - central_widget_height) // 2

        # Create central widget
        self.centralwidget = QtWidgets.QWidget(QMainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.centralwidget.setGeometry(QtCore.QRect(central_widget_x, central_widget_y, central_widget_width, central_widget_height))


        # Set background image
        self.central_widget = QtWidgets.QLabel(self.centralwidget)  # Use self.centralwidget as the parent
        self.central_widget.setGeometry(0, 0, 1168, 827)
        pixmap = QPixmap('/home/mahmoudkafafy/catkin_ws_carlos7/src/gui/photos/background.png')
        self.central_widget.setPixmap(pixmap)
        self.central_widget.setScaledContents(True)

        self.frame = QtWidgets.QFrame(self.centralwidget)
        self.frame.setGeometry(QtCore.QRect(234, 64, 700, 700))
        self.frame.setStyleSheet("QFrame {\n"
"    background: rgba(51, 51, 51, 100); /* RGB color with alpha (100/255) */\n"
"    border-radius:50px;\n"
"\n"
"}\n"
"")
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.label = QtWidgets.QLabel(self.frame)
        self.label.setGeometry(QtCore.QRect(70, 100, 581, 111))
        self.label.setStyleSheet("QLabel\n"
"{\n"
"    color:white;\n"
"    font-family:century gothic;\n"
"    font-size:50px;\n"
"    background:transparent;\n"
"    border:none;\n"
"}")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        self.pushButton = QtWidgets.QPushButton(self.frame)
        self.pushButton.setGeometry(QtCore.QRect(180, 280, 341, 71))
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
        self.pushButton_2 = QtWidgets.QPushButton(self.frame)
        self.pushButton_2.setGeometry(QtCore.QRect(180, 420, 341, 71))
        self.pushButton_2.setStyleSheet("QPushButton\n"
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
        self.pushButton_2.setObjectName("pushButton_2")
        self.toolButton = QtWidgets.QToolButton(self.centralwidget)
        self.toolButton.setGeometry(QtCore.QRect(510, 0, 151, 131))
        self.toolButton.setStyleSheet("QToolButton\n"
"{\n"
"    Background:orange;\n"
"    border-radius:60px;\n"
"}")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("../../../../Downloads/photos-20240515T151702Z-001/photos/Carlos Logo for Black backgrounds.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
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
        self.pushButton_2.clicked.connect(self.switch_to_new_page)

    def switch_to_new_page(self):
                # Create and show the new page
        self.new_page = QMainWindow()
        self.ui = Ui_NewPage()
        self.ui.setupUi(self.new_page)
        self.new_page.show()

    def retranslateUi(self, QMainWindow):
        _translate = QtCore.QCoreApplication.translate
        QMainWindow.setWindowTitle(_translate("QMainWindow", "MainWindow"))
        self.label.setText(_translate("QMainWindow", "WELCOME TO CARLOS"))
        self.pushButton.setText(_translate("QMainWindow", "Printing Mode"))
        self.pushButton_2.setText(_translate("QMainWindow", "Mapping Mode"))
        self.toolButton.setText(_translate("QMainWindow", "..."))

class Ui_NewPage(object):
    def setupUi(self, NewPage):
        NewPage.setObjectName("NewPage")
        NewPage.resize(1168, 1000)

        # Add widgets
        self.return_button = QPushButton("Return to Main", NewPage)
        self.return_button.setGeometry(100, 100, 200, 50)
        self.return_button.clicked.connect(NewPage.close)  # Close the current page

        self.retranslateUi(NewPage)
        QtCore.QMetaObject.connectSlotsByName(NewPage)

    def retranslateUi(self, NewPage):
        _translate = QtCore.QCoreApplication.translate
        NewPage.setWindowTitle(_translate("NewPage", "New Page"))


if __name__ == '__main__':
    # Initialize ROS node
    rospy.init_node('sensor_gui')
    app = QApplication(sys.argv)
    window = QMainWindow()
    ui = Ui_QMainWindow()
    ui.setupUi(window)
    window.show()
    sys.exit(app.exec_())

