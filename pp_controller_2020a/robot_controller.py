#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
import math
from rospy.exceptions import ROSTimeMovedBackwardsException

# Global variables to store wheel velocities
wr = 0.0
wl = 0.0

def Move_Robot():
    rospy.init_node('Move_Robot', anonymous=True)
    vel_msg = Twist()
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=15)
    rate = rospy.Rate(10)
    
    rospy.Subscriber("/wheels", Twist, callback)
    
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

def callback(data):
    global wr, wl

    # Assuming data.linear.x and data.linear.y are in RPM
    wr = float(data.linear.x) * (2 * math.pi / 60)  # Convert to rad/s
    wl = float(data.linear.y) * (2 * math.pi / 60)  # Convert to rad/s

    rospy.loginfo(f"Right Wheel Velocity (rad/s): {wr}, Left Wheel Velocity (rad/s): {wl}")

if __name__ == '__main__':
    try:
        Move_Robot()
    except rospy.ROSInterruptException:
        rospy.loginfo("Node interrupted and shutting down")
'''
#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
import math

# Global variables to store wheel velocities
wr = 0.0
wl = 0.0
def Move_Robot():
    rospy.init_node('Move_Robot', anonymous=True)
    vel_msg = Twist()
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=15)
    rate = rospy.Rate(10)
    rospy.Subscriber("/wheels", Twist, callback)
    
    
    # Define the robot parameters required for simulation:
    r = 0.08 # the wheel radius in meters
    l = 0.42  # the wheel base distance in meters (width of robot)
    
    while not rospy.is_shutdown():
        # Calculate the linear and angular velocities
        global v
        global w
        global wr
        global wl
        v = (r / 2) * (wr + wl)  # Linear Velocity
        w = (r / l) * (wr - wl)  # Angular Velocity

        # Set the linear and angular velocities in the Twist message
        vel_msg.linear.x = v
        vel_msg.linear.y = 0.0
        vel_msg.linear.z = 0.0
        vel_msg.angular.x = 0.0
        vel_msg.angular.y = 0.0
        vel_msg.angular.z = w
        print("Velocity:", vel_msg)
        
        
        # Publish the Twist message to cmd_vel topic
        pub.publish(vel_msg)
        # rospy.spin()
        
        rate.sleep()

def callback(data):
    global wr
    global wl

    wr = float(data.linear.x) * (2*math.pi/60)
    wl = float(data.linear.y) * (2*math.pi/60)
    #print("Right Wheel Velocity:", wr)


if __name__ == '__main__':
    Move_Robot()
'''