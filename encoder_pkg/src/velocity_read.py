#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int16
from std_msgs.msg import Float32 

import serial


def publish_counts():
    # Initialize the ROS node
    rospy.init_node('vel_count', anonymous=True)

    # Create a publisher for the "right_ticks" topic
    pub = rospy.Publisher('vel_count', Float32, queue_size=10)
    #pub2 = rospy.Publisher('left_ticks', Int16, queue_size=10)

    # Configure the serial port
    # Change 'COM8' to match your device and baud rate
    ser = serial.Serial('/dev/ttyUSB0', 115200)
    oldcounts = 0

    try:
        while not rospy.is_shutdown():
            # Read three bytes from the serial port
            bytes_read = ser.read(2)

            # Check if three bytes are read
            if len(bytes_read) == 2:
                # Extract direction from the received bytes
                counts = bytes_read[1] | (bytes_read[0] << 8)
                counts = (counts / 10.0)
                # Convert to signed 16-bit integer
                #counts=counts-32768


                if counts > 1000:
                    pub.publish(0)
                else :
                    pub.publish(counts)
                
                #   counts = -32768
                #   oldcounts = 0
              
                
                #pub2.publish(counts)
                print(counts)
                #oldcounts = counts

    except KeyboardInterrupt:
        # Close the serial port when KeyboardInterrupt (Ctrl+C) is detected
        ser.close()
        print("Serial port closed")


if __name__ == '__main__':
    try:
        publish_counts()
    except rospy.ROSInterruptException:
        pass
