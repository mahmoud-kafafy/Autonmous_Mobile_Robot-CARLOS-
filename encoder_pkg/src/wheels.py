#!/usr/bin/env python3

#########################################################################################################
#Import the required libraries:
import rospy
from geometry_msgs.msg import Twist
import math

def cmd_vel_to_wheels(msg):
    # Extract linear and angular velocities
    linear_vel_x = msg.linear.x
    angular_vel_z = msg.angular.z

    # Wheelbase and wheel radius (adjust as needed)
    wheelbase = 0.42  # meters
    wheel_radius = 0.08  # meters

    # Calculate right and left wheel velocities
    right_wheel_vel = ((linear_vel_x + (angular_vel_z * wheelbase / 2)) / wheel_radius) * (60/(2*math.pi))
    if right_wheel_vel > 20:
        right_wheel_vel = 20
    left_wheel_vel = ((linear_vel_x - (angular_vel_z * wheelbase / 2)) / wheel_radius) * (60/(2*math.pi))
    if left_wheel_vel > 20:
        left_wheel_vel = 20

    # Publish wheel velocities to the 'wheels' topic
    wheels_msg = Twist()

    wheels_msg.linear.x= right_wheel_vel
    wheels_msg.linear.y = left_wheel_vel
    wheels_pub.publish(wheels_msg)

if __name__ == '__main__':
    rospy.init_node('cmd_vel_to_wheels_node')

    # Subscribe to the 'cmd_vel' topic
    cmd_vel_sub = rospy.Subscriber('/cmd_vel', Twist, cmd_vel_to_wheels)

    # Create a publisher for the 'wheels' topic
    wheels_pub = rospy.Publisher('/wheels', Twist, queue_size=10)

    rospy.spin()
