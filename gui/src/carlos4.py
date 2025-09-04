import sys
import rospy
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QDialog
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import Qt, pyqtSlot, QRect, QCoreApplication
from PyQt5 import QtCore, QtGui, QtWidgets
import rospy
from geometry_msgs.msg import Twist
from std_msgs.msg import Int16
from hdl_graph_slam.srv import SaveMap

import open3d as o3d
import numpy as np
import matplotlib.pyplot as plt



class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1168, 827)
        MainWindow.setStyleSheet("#MainWindow\n"
"{\n"
"    background:url(:/images/background.png);\n"
"}")

        # Get the size of the screen
        screen_resolution = QApplication.desktop().screenGeometry()
        screen_width, screen_height = screen_resolution.width(), screen_resolution.height()

        # Calculate the position of the main window to center it
        window_width, window_height = 1168, 827  # Size of the main window
        window_x = (screen_width - window_width) // 2
        window_y = (screen_height - window_height) // 2

        MainWindow.setGeometry(QtCore.QRect(window_x, window_y, window_width, window_height))

        # Create central widget
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # Set background image
        self.central_widget = QtWidgets.QLabel(self.centralwidget)
        self.central_widget.setGeometry(0, 0, 1168, 827)
        pixmap = QPixmap('/home/mahmoudkafafy/catkin_ws_carlos7/src/gui/photos/background.png')
        self.central_widget.setPixmap(pixmap)
        self.central_widget.setScaledContents(True)

        self.frame = QtWidgets.QFrame(self.centralwidget)
        self.frame.setGeometry(QtCore.QRect(234, 64, 700, 700))
        self.frame.setStyleSheet("QFrame {\n"
                                  "    background: rgba(51, 51, 51, 100); /* RGB color with alpha (100/255) */\n"
                                  "    border-radius:50px;\n"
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
        self.label_2 = QtWidgets.QLabel(self.frame)
        self.label_2.setGeometry(QtCore.QRect(550, 270, 80, 80))
        self.label_2.setAutoFillBackground(False)
        self.label_2.setStyleSheet("    background:transparent;\n"
                                    "    border:none;")
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap("../photos/printmainicon.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setObjectName("label_2")
        self.label_3 = QtWidgets.QLabel(self.frame)
        self.label_3.setGeometry(QtCore.QRect(560, 410, 80, 80))
        self.label_3.setStyleSheet("    background:transparent;\n"
                                    "    border:none;")
        self.label_3.setText("")
        self.label_3.setPixmap(QtGui.QPixmap("../photos/map.png"))
        self.label_3.setScaledContents(True)
        self.label_3.setObjectName("label_3")
        self.toolButton = QtWidgets.QToolButton(self.centralwidget)
        self.toolButton.setGeometry(QtCore.QRect(510, 0, 151, 131))
        self.toolButton.setStyleSheet("QToolButton\n"
                                      "{\n"
                                      "    Background:orange;\n"
                                      "    border-radius:60px;\n"
                                      "}")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("../../../../Downloads/photos-20240515T151702Z-001/photos/Carlos Logo for Black backgrounds.png"),
                       QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.toolButton.setIcon(icon)
        self.toolButton.setIconSize(QtCore.QSize(150, 150))
        self.toolButton.setObjectName("toolButton")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1168, 20))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        self.pushButton_2.clicked.connect(self.switch_to_new_page)
        self.pushButton.clicked.connect(self.switch_to_new_page2)

    def switch_to_new_page(self):
        # Create and show the new page
        self.new_page = QDialog()
        self.ui = Ui_Dialog2()
        self.ui.setupUi(self.new_page)
        self.new_page.show()
    def switch_to_new_page2(self):
        # Create and show the new page
        self.new_page2 = QDialog()
        #self.ui = Ui_Dialog()
        self.ui.setupUi(self.new_page2)
        self.new_page2.show()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label.setText(_translate("MainWindow", "WELCOME TO CARLOS"))
        self.pushButton.setText(_translate("MainWindow", "Printing Mode"))
        self.pushButton_2.setText(_translate("MainWindow", "Mapping Mode"))
        self.toolButton.setText(_translate("MainWindow", "..."))

class Ui_Dialog2(QDialog):
    def __init__(self):
        super().__init__()
        rospy.init_node('ui_node', anonymous=True)

        # Define ROS publishers for Twist and Int16 messages
        self.twist_publisher = rospy.Publisher('/wheels', Twist, queue_size=10)
        self.pub = rospy.Publisher('/start_robot', Int16, queue_size=10)

    def setupUi(self, Dialog):
        
        Dialog.setObjectName("Dialog")
        Dialog.setEnabled(True)
        Dialog.resize(1168, 827)
        Dialog.setObjectName("MainWindow")
        Dialog.resize(1168, 827)
        Dialog.setStyleSheet("#MainWindow\n"
"{\n"
"    background:url(:/images/background.png);\n"
"}")

        # Get the size of the screen
        screen_resolution = QApplication.desktop().screenGeometry()
        screen_width, screen_height = screen_resolution.width(), screen_resolution.height()

        # Calculate the position of the main window to center it
        window_width, window_height = 1168, 827  # Size of the main window
        window_x = (screen_width - window_width) // 2
        window_y = (screen_height - window_height) // 2

        Dialog.setGeometry(QtCore.QRect(window_x, window_y, window_width, window_height))

        # Create central widget
        self.centralwidget = QtWidgets.QWidget(Dialog)
        self.centralwidget.setObjectName("centralwidget")

        # Set background image
        self.central_widget = QtWidgets.QLabel(self.centralwidget)
        self.central_widget.setGeometry(0, 0, 1168, 827)
        pixmap = QPixmap('/home/mahmoudkafafy/catkin_ws_carlos7/src/gui/photos/map_background.png')
        self.central_widget.setPixmap(pixmap)
        self.central_widget.setScaledContents(True)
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
        self.mapphoto.setPixmap(QtGui.QPixmap("/home/mahmoudkafafy/catkin_ws_carlos7/src/gui/photos/a7oot soora"))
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

        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.pushButton_5.setText(_translate("Dialog", "Back to Main Window"))
        self.Generatemap.setText(_translate("Dialog", "Generate Map"))
        self.StartMap.setText(_translate("Dialog", "Start Mapping "))
        self.pushButton_3.setText(_translate("Dialog", "Right"))
        self.pushButton_2.setText(_translate("Dialog", "Left"))
        self.pushButton.setText(_translate("Dialog", "Forward"))
        self.pushButton_4.setText(_translate("Dialog", "Backward"))
        self.label.setText(_translate("Dialog", "Manuel Control"))
        self.viewmap.setText(_translate("Dialog", "View Map"))

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)
        self.pushButton_5.clicked.connect(Dialog.close)  # Close the current page

        # Connect button press and release events to the respective methods
        self.pushButton.pressed.connect(self.publish_forward)
        self.pushButton.released.connect(self.stop_motion)
        self.pushButton_2.pressed.connect(self.publish_left)
        self.pushButton_2.released.connect(self.stop_motion)
        self.pushButton_3.pressed.connect(self.publish_right)
        self.pushButton_3.released.connect(self.stop_motion)
        self.pushButton_4.pressed.connect(self.publish_backward)
        self.pushButton_4.released.connect(self.stop_motion)
        self.StartMap.clicked.connect(lambda: self.start_callback())
        self.Generatemap.clicked.connect(lambda: self.Generatemap_callback())
        self.viewmap.clicked.connect(lambda: self.viewmap_callback())

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.pushButton.setText(_translate("Dialog", "Forward"))
        self.pushButton_2.setText(_translate("Dialog", "Left"))
        self.pushButton_3.setText(_translate("Dialog", "Right"))
        self.pushButton_4.setText(_translate("Dialog", "Backward"))
        self.pushButton_5.setText(_translate("Dialog", "Back to Main Window"))

    def publish_twist(self, right_wheel, left_wheel):
        twist_msg = Twist()
        twist_msg.linear.x = right_wheel
        twist_msg.linear.y = left_wheel
        self.twist_publisher.publish(twist_msg)

    def stop_motion(self):
        self.publish_twist(0.0, 0.0)

    def publish_forward(self):
        self.publish_twist(20.0, 20.0)

    def publish_left(self):
        self.publish_twist(20.0, 0.0)

    def publish_right(self):
        self.publish_twist(0.0, 20.0)

    def publish_backward(self):
        self.publish_twist(-20.0, -20.0)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_W:
            self.publish_forward()
        elif event.key() == Qt.Key_A:
            self.publish_left()
        elif event.key() == Qt.Key_S:
            self.publish_backward()
        elif event.key() == Qt.Key_D:
            self.publish_right()
    
    def start_callback(self):
        value_to_publish = 1
        self.pub.publish(value_to_publish)
    
    def viewmap_callback(self):
     
        # Load the point cloud from the .pcd file
        pcd = o3d.io.read_point_cloud("/home/mahmoudkafafy/map.pcd")

        # Print some basic information about the point cloud
        print(pcd)
        print(np.asarray(pcd.points))

        # Visualize the point cloud
        o3d.visualization.draw_geometries([pcd])

    
    def Generatemap_callback(self):
        try:
            # Wait for the service to become available
            rospy.wait_for_service('/hdl_graph_slam/save_map')
            try:
                save_map = rospy.ServiceProxy('/hdl_graph_slam/save_map', SaveMap)
                destination_path = '/home/mahmoudkafafy/catkin_ws_carlos7/src/gui/maps/map.pcd'
                response = save_map(resolution=0.05, destination=destination_path)
                if response:
                    print("Map saved successfully!")
                    
                    # Load the point cloud from the saved file
                    pcd = o3d.io.read_point_cloud(destination_path)
                    
                    # Set up a viewpoint (camera)
                    vis = o3d.visualization.Visualizer()
                    vis.create_window(visible=False)
                    vis.add_geometry(pcd)
                    ctr = vis.get_view_control()
                    parameters = o3d.camera.PinholeCameraParameters()
                    parameters.extrinsic = ctr.convert_to_pinhole_camera_parameters().extrinsic
                    parameters.intrinsic = ctr.convert_to_pinhole_camera_parameters().intrinsic
                    parameters.intrinsic.set_intrinsics(640, 480, 525, 525, 320, 240)
                    vis.get_view_control().convert_from_pinhole_camera_parameters(parameters)

                    # Capture the image
                    vis.poll_events()
                    vis.update_renderer()
                    image = vis.capture_screen_float_buffer(do_render=True)
                    vis.destroy_window()

                    # Convert the image to numpy array
                    image_np = np.asarray(image)

                    # Save the image using Matplotlib
                    image_path = '/home/mahmoudkafafy/catkin_ws_carlos7/src/gui/maps/map_image.png'
                    plt.imsave(image_path, image_np)
                    print(f"Image saved successfully at {image_path}")
                    
            except rospy.ServiceException as e:
                print("Service call failed: %s" % e)
        except rospy.ROSException as e:
            print("Service /hdl_graph_slam/save_map not available: %s" % e)

if __name__ == '__main__':
    # Initialize ROS node
    app = QApplication(sys.argv)
    window = QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(window)
    window.show()
    sys.exit(app.exec_())
