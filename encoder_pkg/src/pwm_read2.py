#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int16
from std_msgs.msg import Float32 

import serial


def publish_counts():
    # Initialize the ROS node
    rospy.init_node('count_publisher2', anonymous=True)

    # Create a publisher for the "right_ticks" topic
    pub = rospy.Publisher('left_ticks', Int16, queue_size=10)
    pub2 = rospy.Publisher('vel_count2', Float32, queue_size=10)
    pub3 = rospy.Publisher('pwm2', Int16, queue_size=10)


    # Configure the serial port
    # Change 'COM8' to match your device and baud rate
    ser = serial.Serial('/dev/ttyUSB1', 115200)
    oldcounts = 0

    try:
        while not rospy.is_shutdown():
            # Read three bytes from the serial port
            bytes_read = ser.read(5)

            # Check if three bytes are read
            if len(bytes_read) == 5:
                # Extract direction from the received bytes
                counts = bytes_read[0] | (bytes_read[1] << 8)
                # Convert to signed 16-bit integer
                #counts=counts-32768


                if counts > 1000:
                    counts=(counts-65536)*1
                    pub.publish(counts)
                else :
                    counts=counts*1
                    pub.publish(counts)
                
                
                #   counts = -32768
                #   oldcounts = 0
              
                
                #pub2.publish(counts)
                print(f"count 2: {counts}") 
                #oldcounts = counts
                velocity = bytes_read[3] | (bytes_read[2] << 8)
                velocity= (velocity / 10.0)

                if velocity > 1000:
                    pub2.publish(0)
                else :
                    pub2.publish(velocity)
               # print(f"velocity={velocity}") 
                pwm=bytes_read[4] 

                pub3.publish(pwm)   

    except KeyboardInterrupt:
        # Close the serial port when KeyboardInterrupt (Ctrl+C) is detected
        ser.close()
        print("Serial port closed")


if __name__ == '__main__':
    try:
        publish_counts()
    except rospy.ROSInterruptException:
        pass
