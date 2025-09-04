#!/usr/bin/env python3
'''
import rospy
from geometry_msgs.msg import Twist

def talker():
    rospy.init_node('talker', anonymous=True)
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    rate = rospy.Rate(0.1) # 10hz
    while not rospy.is_shutdown():
        twist_msg = Twist()
        twist_msg.linear.x = 22  
        for # Setting linear speed to 0.6 m/s
        #twist_msg.angular.z = 0.0 # Setting angular speed to 0.0 rad/s
        pub.publish(twist_msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass
        
'''


import rospy
from geometry_msgs.msg import Twist

# Callback function to handle incoming Twist messages from the 'omar' topic
def omar_callback(msg):
    global twist_msg
    twist_msg.linear.x = msg.linear.x

def talker():
    rospy.init_node('talker', anonymous=True)
    pub = rospy.Publisher('/cmdd_vel', Twist, queue_size=10)
    pub2 = rospy.Publisher('/cmdd_vel2', Twist, queue_size=10)
    rospy.Subscriber('omar', Twist, omar_callback)  # Subscribe to the 'omar' topic
    rate = rospy.Rate(2) # 10hz
    while not rospy.is_shutdown():
        pub.publish(twist_msg)
        #rospy.sleep(2)  # Delay of 0.5 seconds
        pub2.publish(twist_msg)
        rate.sleep()

if __name__ == '__main__':
    twist_msg = Twist()  # Initialize Twist message
    try:
        talker()
    except rospy.ROSInterruptException:
        pass
