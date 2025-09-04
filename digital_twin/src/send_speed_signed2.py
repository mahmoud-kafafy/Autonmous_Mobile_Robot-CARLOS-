#!/usr/bin/env python3

import rospy
from std_msgs.msg import Float32, Int16  # Import Int16 for right_ticks

# Initialize variables to hold the values of vel_count and right_ticks
vel_count = 0.0
right_ticks = 0

# Publisher for the modified vel_count
modified_vel_pub = None

# Callback function for the vel_count topic
def vel_count_callback(msg):
    global vel_count
    vel_count = msg.data
    update_and_publish_vel_count()

# Callback function for the right_ticks topic
def right_ticks_callback(msg):
    global right_ticks
    right_ticks = msg.data
    update_and_publish_vel_count()

# Function to check right_ticks, update vel_count, and publish it
def update_and_publish_vel_count():
    global vel_count, right_ticks
    modified_vel_count = -abs(vel_count) if right_ticks < 0 else abs(vel_count)
    rospy.loginfo(f"Publishing modified vel_count: {modified_vel_count}")
    modified_vel_pub.publish(modified_vel_count)

def listener():
    global modified_vel_pub
    
    # Initialize the ROS node
    rospy.init_node('vel_count_modifier10', anonymous=True)
    
    # Define the publisher
    modified_vel_pub = rospy.Publisher("mod_pwm", Float32, queue_size=10)
    
    # Subscribe to the topics
    rospy.Subscriber("pwm", Float32, vel_count_callback)
    rospy.Subscriber("right_ticks", Int16, right_ticks_callback)
    
    # Keep the node running
    rospy.spin()

if __name__ == '__main__':
    try:
        listener()
    except rospy.ROSInterruptException:
        pass

