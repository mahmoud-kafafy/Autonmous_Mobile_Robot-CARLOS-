#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int32
import serial
import time




def my_callback(data):
    
    mydata = data.data
    rospy.loginfo("I Heard %s" % mydata)
     #time.sleep(1)  # Allow time for the Arduino to settle down
     
     
     # Define the string to send
    #message_to_send = "a"  # Replace with your desired string

    # Encode the string as bytes (required for serial communication)
    #byte_to_send = mydata.encode()  # UTF-8 encoding is common

    # Define the byte to send
    #speed = 0  # Example value for the byte

    # Create a bytes object containing the byte to send
    byte_to_send = bytes([mydata])

    # Write the byte to the serial port
    BytesWritten = SerialObj.write(byte_to_send)

    # Print the number of bytes written
    print('BytesWritten = ', BytesWritten)

   # SerialObj.close()  # Close the serial port


def listener():
    global SerialObj
    rospy.init_node('printing', anonymous=True)
    SerialObj = serial.Serial('/dev/ttyUSB0', baudrate=115200, bytesize=8, parity='N', stopbits=1)   #(sudo dmesg | tail)
    rospy.Subscriber('print_topic', Int32 , my_callback)
    rospy.spin()
    SerialObj.close()


if __name__ == '__main__':
    try:
        listener()
    except rospy.ROSInterruptException:
        pass
            
