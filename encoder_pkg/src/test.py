#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int16

  # Initialize ticks variables
left_tickss = 0
right_tickss = 0

# Callback function for left ticks subscriber
def left_ticks_callback(msg):
    rospy.loginfo("Left ticks received: %d", msg.data)
    global right_tickss
    right_tickss =  msg.data

# Callback function for right ticks subscriber
def right_ticks_callback(msg):
    global left_tickss
    left_tickss = msg.data
    rospy.loginfo("Right ticks received: %d", msg.data)

def publish_ticks():
    # Initialize ROS node
    rospy.init_node('ticks_publisher', anonymous=True)

    # Create publishers for left and right ticks
    left_ticks_pub = rospy.Publisher('left_ticks', Int16, queue_size=10)
    right_ticks_pub = rospy.Publisher('right_ticks', Int16, queue_size=10)

    # Set the publishing rate (in Hz)
    rate = rospy.Rate(10)  # 10 Hz

  
    # Initialize subscribers for left and right ticks
    rospy.Subscriber('stm1', Int16, left_ticks_callback)
    rospy.Subscriber('stm2', Int16, right_ticks_callback)

    while not rospy.is_shutdown():
        # Increment tick counts (for demonstration purposes)
        # Publish left and right ticks counts
        left_ticks_pub.publish(left_tickss)
        right_ticks_pub.publish(right_tickss)

        # Log the published tick counts
        rospy.loginfo("Left ticks published: %d, Right ticks published: %d", left_tickss, right_tickss)

        # Sleep to maintain the publishing rate
        rate.sleep()

if __name__ == '__main__':
    try:
        publish_ticks()
    except rospy.ROSInterruptException:
        pass
