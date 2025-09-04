#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Point, Pose
from std_msgs.msg import Float32, Int32
from nav_msgs.msg import Odometry
import numpy as np
import math
import pandas as pd

#Reading Robot Path
robot_path = []  # Array to store all coordinates (X, Y, theta)
position_des = Point()  # Current target position (X, Y, theta)
current_index = 0  # Track the current position in the path
position = [0, 0]
position_des_0 = np.zeros((1,3))
distance = 0

def publish_from_excel():
  global robot_path, position_des, current_index, position_des_0
  
  # Initialize ROS node
  rospy.init_node('excel_to_ros_publisher', anonymous=True)
    
  # Create publisher
  des_pos_pub = rospy.Publisher('/desired_position', Point, queue_size=10)
  goal_pub = rospy.Publisher('/goal_pos', Point, queue_size=10)
  distance_pub = rospy.Publisher('/distance', Float32, queue_size=10)
  current_index_pub = rospy.Publisher('/current_index', Int32, queue_size=10)

  # # Publish rate
  # rate = rospy.Rate(1)

  # Read Excel file
  df = pd.read_excel("/home/mahmoudkafafy/catkin_ws_carlos7/src/encoder_pkg/src/square.xlsx", sheet_name="Drawing1&COOR")
  # Extract X, Y, and theta columns and create a list of tuples
  robot_path = [(row['X'], row['Y'], row['theta']) for _, row in df.iterrows()]
  # Extract the last row from the DataFrame
  goal_loc = df.iloc[-1]
    
  while not rospy.is_shutdown():
    goal = Point()
    goal.x = goal_loc[0]
    goal.y = goal_loc[1]
    goal_pub.publish(goal)
    distance_pub.publish(distance)
    robot_has_reached_point(position_des)
    current_index_pub.publish(current_index)
    if current_index < len(robot_path):
      position_des_0 = robot_path[current_index]
      position_des.x = position_des_0[0]
      position_des.y = position_des_0[1]
      position_des.z = position_des_0[2]
      des_pos_pub.publish(position_des)
      # rate.sleep()  # Adjust sleep time as needed
    else:
      print("Robot has reached the final destination.")
   
def robot_has_reached_point(position_des):
  global current_index, position, distance
  
  distance = math.sqrt((position[0]-position_des.x)**2 + (position[1]-position_des.y)**2)
  
  if distance <= 0.08:
    current_index += 1
      
def callback(data):
  global position
  
  msg = data
  
  pos_msg = Pose()
  
  pos_msg.position.x = round(msg.pose.pose.position.x, 4)		#Round the value of x to 4 decimal places
  pos_msg.position.y = round(msg.pose.pose.position.y, 4)		#Round the value of y to 4 decimal places
  pos_msg.position.z = round(msg.pose.pose.position.z, 4)		#Round the value of y to 4 decimal places
  
  position = [pos_msg.position.x, pos_msg.position.y]
  
sub = rospy.Subscriber('/odom_trans', Odometry, callback)
# sub = rospy.Subscriber('/odometry/filtered', Odometry, callback)
        
if __name__ == '__main__':
  try:
    publish_from_excel()
  except rospy.ROSInterruptException:
    pass
