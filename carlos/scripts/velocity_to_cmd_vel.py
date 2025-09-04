#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
from std_msgs.msg import Float32
import math
from rospy.exceptions import ROSTimeMovedBackwardsException

# Global variables to store wheel velocities
wr = 0.0  # Right wheel velocity (rad/s)
wl = 0.0  # Left wheel velocity (rad/s)

def Move_Robot():
    rospy.init_node('Move_Robot', anonymous=True)
    vel_msg = Twist()
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=15)
    rate = rospy.Rate(10)
    
    # Subscribe to vel_count and vel_count2 topics
    rospy.Subscriber("/vel_count2", Float32, callback_right_wheel)
    rospy.Subscriber("/vel_count", Float32, callback_left_wheel)
    
    # Define the robot parameters:
    r = 0.08  # Wheel radius in meters
    l = 0.42  # Wheelbase distance in meters (width of robot)
    
    rospy.loginfo("Move_Robot node started")

    while not rospy.is_shutdown():
        try:
            global v, w, wr, wl

            # Calculate linear and angular velocities
            v = (r / 2) * (wr + wl)  # Linear velocity
            w = (r / l) * (wr - wl)  # Angular velocity

            # Set velocities in the Twist message
            vel_msg.linear.x = v
            vel_msg.linear.y = 0.0
            vel_msg.linear.z = 0.0
            vel_msg.angular.x = 0.0
            vel_msg.angular.y = 0.0
            vel_msg.angular.z = w

            rospy.loginfo(f"Linear Velocity: {v}, Angular Velocity: {w}")

            # Publish the Twist message to cmd_vel topic
            pub.publish(vel_msg)
            
            rate.sleep()
        except ROSTimeMovedBackwardsException as e:
            rospy.logwarn(f"Simulated time moved backwards: {e}")
            # Handle time jumps or exceptions here if needed

def callback_right_wheel(data):
    global wr
    wr = float(data.data) * (2 * math.pi / 60)  # Convert RPM to rad/s
    rospy.loginfo(f"Right Wheel Velocity (rad/s): {wr}")

def callback_left_wheel(data):
    global wl
    wl = float(data.data) * (2 * math.pi / 60)  # Convert RPM to rad/s
    rospy.loginfo(f"Left Wheel Velocity (rad/s): {wl}")

if __name__ == '__main__':
    try:
        Move_Robot()
    except rospy.ROSInterruptException:
        rospy.loginfo("Node interrupted and shutting down")
