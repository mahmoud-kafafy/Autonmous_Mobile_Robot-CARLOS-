#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist
import serial

# Callback function to handle incoming Twist messages
def cmd_vel_callback(msg):
    global SerialObj
    # Define the bytes to send
        
    # Define the bytes to send

    
    speed = msg.linear.x 
    #print(f"speed motor 1 : {speed}") 
    speed*=10             # Example value for the first byte
    # Print the number of bytes written
    direction_byte = 0 
   
    if speed < 0:
        direction_byte = 10  # Example value for the second byte
        speed = speed * -1 

    speed = int(speed) 
    # Extract most significant byte
    byte2 = speed >> 8  # Shift right by 8 bits
    # Extract least significant byte
    byte1 = speed & 0xFF  # Bitwise AND with 0xFF to mask out only the last 8 

    bytes_to_send = bytes([byte1, byte2, direction_byte]) 

    # Write the bytes to the serial port
    BytesWritten = SerialObj.write(bytes_to_send)

    # Write the bytes to the serial port
   # BytesWritten = SerialObj.write(bytes_to_send)

if __name__ == "__main__":
    try:
        # Initialize the ROS node
        rospy.init_node('motor_1')

        # Configure the serial port
        SerialObj = serial.Serial('/dev/ttyUSB2', baudrate=115200, bytesize=8, parity='N', stopbits=1)   #(sudo dmesg | tail)

        # Subscribe to the cmd_vel topic
        rospy.Subscriber('/wheels', Twist, cmd_vel_callback)
        #rospy.Subscriber('/cmdd_vel', Twist, cmd_vel_callback)

        # Spin ROS
        rospy.spin()

        # Close the serial port when the node is shutdown
        SerialObj.close()
    except rospy.ROSInterruptException:
        pass
