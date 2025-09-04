#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int16
import serial
import matplotlib.pyplot as plt
from datetime import datetime

# Global variables for storing time and counts
times = []
counts = []

def publish_counts():
    global times, counts

    # Initialize the ROS node
    rospy.init_node('count2_publisher', anonymous=True)

    # Create a publisher for the "left_ticks" topic
    pub2 = rospy.Publisher('left_ticks', Int16, queue_size=10)

    # Configure the serial port
    ser = serial.Serial('/dev/ttyUSB1', 115200)

    try:
        while not rospy.is_shutdown():
            # Read two bytes from the serial port
            bytes_read = ser.read(2)

            # Check if two bytes are read
            if len(bytes_read) == 2:
                # Extract direction from the received bytes
                count = bytes_read[0] | (bytes_read[1] << 8)
                # Convert to signed 16-bit integer
                count -= 32768

                # Store current time
                current_time = datetime.now()

                # Append time and counts to their respective lists
                times.append(current_time)
                counts.append(count)

                print(f"Count: {count}, Time: {current_time}")

                # Publish counts to the "left_ticks" topic
                pub2.publish(count)

    except KeyboardInterrupt:
        # Close the serial port when KeyboardInterrupt (Ctrl+C) is detected
        ser.close()
        print("Serial port closed")

        # Plot counts against time when KeyboardInterrupt is raised
        plot_counts()

def plot_counts():
    global times, counts

    # Convert time to seconds for plotting
    time_seconds = [(t - times[0]).total_seconds() for t in times]

    # Create the plot
    plt.plot(time_seconds, counts)
    plt.xlabel('Time (s)')
    plt.ylabel('Counts')
    plt.title('Counts vs Time')
    plt.grid(True)
    plt.show()

if __name__ == '__main__':
    try:
        publish_counts()
    except rospy.ROSInterruptException:
        pass
