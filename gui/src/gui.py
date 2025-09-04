#!/usr/bin/env python3
import sys
import rospy
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import *
from std_msgs.msg import String , Int16 # Import ROS String message type
from PyQt5.QtWidgets import *


class SensorWindow(QMainWindow):
    def __init__(self, ros_node, main_window):
        super().__init__()

        # Set window title and geometry
        self.setWindowTitle("Sensor 2 GUI")
        self.setGeometry(100, 100, 1000, 1000)

        # Add label to display sensor readings
        self.sensor_label = QLabel('Sensor 2 Reading: N/A', self)
        self.sensor_label.setGeometry(50, 50, 200, 30)
        self.sensor_label.setAlignment(Qt.AlignCenter)

        # Create ROS subscriber for second sensor
        rospy.Subscriber('sensor_data_2', String, self.sensor_callback)

        # Store reference to ROS node and main window
        self.ros_node = ros_node
        self.main_window = main_window

        # Add button to go back to the main window
        self.back_button = QPushButton('Back to Sensor 1', self)
        self.back_button.setGeometry(50, 100, 150, 50)
        self.back_button.clicked.connect(self.go_back)

    def sensor_callback(self, msg):
        # Update sensor reading label when new message is received
        self.update_sensor_reading(str(msg.data))

    def update_sensor_reading(self, reading):
        # Update sensor reading label
        self.sensor_label.setText('Sensor 2 Reading: ' + reading)

    def go_back(self):
        # Hide current sensor window and show main window again
        self.hide()
        self.main_window.show()



class MainWindow(QMainWindow):
    def __init__(self, ros_node):
        super().__init__()

        # Set window title and geometry
        self.setWindowTitle("Sensor GUI")
        self.setGeometry(100, 100, 1000, 1000)

        # Set background image
        self.central_widget = QLabel(self)
        self.central_widget.setGeometry(0, 0, 1000, 1000)
        pixmap = QPixmap('/home/mahmoudkafafy/catkin_ws_carlos7/src/gui/photos/Carlos Logo for White backgrounds.png')
        self.central_widget.setPixmap(pixmap)
        self.central_widget.setScaledContents(True)

        # Button to switch sensor view
        self.button = QPushButton('', self)  # Set text to empty
        self.button.setGeometry(50, 800, 100, 100)
        self.button.setIcon(QIcon('/home/mahmoudkafafy/catkin_ws_carlos7/src/gui/photos/1055446.png'))  # Set icon
        self.button.setIconSize(QSize(150, 50))  # Set icon size
        self.button.clicked.connect(self.switch_to_sensor_2)

        # Label to display sensor readings
        self.sensor_label = QLabel(self)
        self.sensor_label.setGeometry(10, 200, 250, 100)
        self.sensor_label.setAlignment(Qt.AlignCenter)
        self.update_sensor_label("N/A")  # Initialize with "N/A"

        button_diameter = 100

         # Setup buttons with new x-coordinate at 600
        self.button1 = QPushButton('Button 1', self)
        self.button1.setGeometry(600, 160, 200, 50)  # Moved to x=600
        self.setup_animation(self.button1, QRect(600, 160, 200, 50), QRect(595, 155, 210, 60))
        self.button1.clicked.connect(lambda: self.publish_number(1))

        self.button2 = QPushButton('Button 2', self)
        self.button2.setGeometry(600, 220, 200, 50)  # Moved to x=600
        self.setup_animation(self.button2, QRect(600, 220, 200, 50), QRect(595, 215, 210, 60))
        self.button2.clicked.connect(lambda: self.publish_number(2))

        self.button3 = QPushButton('Button 3', self)
        self.button3.setGeometry(600, 280, 200, 50)  # Moved to x=600
        self.setup_animation(self.button3, QRect(600, 280, 200, 50), QRect(595, 275, 210, 60))
        self.button3.clicked.connect(lambda: self.publish_number(3))

        # ROS setup (assume ROS is correctly configured)
        self.ros_node = ros_node
        self.publisher = rospy.Publisher('start_robot', Int16, queue_size=10)
        rospy.Subscriber('/omar_data', Int16, self.sensor_callback)

    def setup_animation(self, button, start_rect, end_rect):
        animation = QPropertyAnimation(button, b"geometry")
        animation.setDuration(200)
        animation.setStartValue(start_rect)
        animation.setEndValue(end_rect)

        # Fixing event handlers
        def enter_event_handler(event):
            animation.setDirection(QAbstractAnimation.Forward)
            animation.start()
            super(QPushButton, button).enterEvent(event)

        def leave_event_handler(event):
            animation.setDirection(QAbstractAnimation.Backward)
            animation.start()
            super(QPushButton, button).leaveEvent(event)

        button.enterEvent = enter_event_handler
        button.leaveEvent = leave_event_handler
    def create_button_with_animation(self, text, x, y):
        button = QPushButton(text, self)
        button.setGeometry(x, y, 200, 50)

        # Set up an animation for the button
        animation = QPropertyAnimation(button, b"geometry")
        animation.setDuration(200)
        start_rect = QRect(x, y, 200, 50)
        end_rect = QRect(x - 5, y - 5, 210, 60)
        animation.setStartValue(start_rect)
        animation.setEndValue(end_rect)

        # Connect hover events to start/stop the animation
        button.enterEvent = lambda event, anim=animation: anim.start()
        button.leaveEvent = lambda event, anim=animation: anim.stop()

        return button

    def publish_number(self, number):
        """ Publish a given number to the ROS topic. """
        self.publisher.publish(number)

    def update_sensor_label(self, value):
        """ Update the sensor label text with new sensor reading, applying distinct styles. """
        self.sensor_label.setText(f'<span style="color: #2e2f30; font-family: Verdana; font-weight: normal; font-size: 20px;">Sensor 1 Reading: </span>'
                                  f'<span style="color: #2e2f30; font-weight: bold; font-size: 20px; border: 2px solid #2e2f30; '
                                  f'border-radius: 8px; padding: 4px; background-color: #f0f0f0;">{value}</span>')

    def sensor_callback(self, msg):
        """ Handle new message from ROS. """
        self.update_sensor_reading(str(msg.data))

    def update_sensor_reading(self, reading):
        """ Update sensor reading label with the received data. """
        self.update_sensor_label(reading)

    def switch_to_sensor_2(self):
        """ Switch to a different sensor view or window. """
        self.sensor_window = SensorWindow(self.ros_node, self)
        self.sensor_window.show()



if __name__ == '__main__':
    # Initialize ROS node
    rospy.init_node('sensor_gui')

    app = QApplication(sys.argv)
    window = MainWindow(rospy)
    window.show()
    sys.exit(app.exec_())
