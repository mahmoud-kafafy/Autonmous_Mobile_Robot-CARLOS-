#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Pose, Point
from std_msgs.msg import Int32, Float32
from nav_msgs.msg import Odometry
import numpy as np
import pandas as pd
from scipy import signal

printer = [] # Array to store print line type
line_type = 1
print_line = 0
distance = 0
current_index = 0
position = [0, 0]
position_des = Point()  # Current target position (X, Y, theta)

def print_publisher():
  global line_type, print_line, printer, position_des
  # Initialize ROS node
  rospy.init_node('print_publisher', anonymous=True)
    
  # Create publisher
  print_pub = rospy.Publisher('/print_topic', Int32, queue_size=10)
  line_type_pub = rospy.Publisher('/line_type', Int32, queue_size=10)
    
  # Publish rate
  rate = rospy.Rate(10)
    
  # Read Excel file
  df = pd.read_excel("/home/mahmoudkafafy/catkin_ws_carlos7/src/encoder_pkg/src/square.xlsx", sheet_name="Drawing1&COOR")
  # Extract print column and create a list
  line_type_list = [(row['Print']) for _, row in df.iterrows()]
  # Generate square wave
  square_wave = generate_square_wave(0.25, 100, 10)
    
  while not rospy.is_shutdown():
    # robot_has_reached_point(position_des)
    if current_index.data < len(line_type_list):
      line_type = line_type_list[current_index.data]
      line_type_pub.publish(int(line_type))
      if distance.data > 0.25:
        print_pub.publish(0)
      else:
        if line_type == 0:
          # Publish square wave alternating values (0 and 1)
          for value in square_wave:
            print_pub.publish(int(value)) # Publish the square wave value
            rospy.loginfo("Published square wave value: %d", int(value))
            line_type = line_type_list[current_index.data]
            if line_type == 1:
              break
            rate.sleep()  # Maintain the loop rate
        else:
          # If line_type != 0, publish a constant value (1)
          print_pub.publish(1)
          rospy.loginfo("Published constant value: 1")
          rate.sleep()  # Maintain the loop rate
    else:
      print("Robot has reached the final destination.")
      
def generate_square_wave(frequency, duration, sampling_rate=100):
    """Generates a square wave with given frequency and duration using scipy."""
    t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
    square_wave = signal.square(2 * np.pi * frequency * t)
    # Convert square wave from -1, 1 to 0, 1
    square_wave = (square_wave + 1) / 2
    return square_wave
    
def distance_cb(data):
  global distance
  
  distance=data
  
distance_sub = rospy.Subscriber('/distance', Float32, distance_cb) 
    
def current_index_cb(data):
  global current_index
  
  current_index=data
  
current_index_sub = rospy.Subscriber('/current_index', Int32, current_index_cb)    
    
def des_pos_cb(data):
  global position_des
  
  position_des=data
  
des_pos_sub = rospy.Subscriber('/desired_position', Point, des_pos_cb)
      
def odom_cb(data):
  global position
  
  msg = data
  
  pos_msg = Pose()
  
  pos_msg.position.x = round(msg.pose.pose.position.x, 4)		#Round the value of x to 4 decimal places
  pos_msg.position.y = round(msg.pose.pose.position.y, 4)		#Round the value of y to 4 decimal places
  pos_msg.position.z = round(msg.pose.pose.position.z, 4)		#Round the value of y to 4 decimal places
  
  position = [pos_msg.position.x, pos_msg.position.y]
  
odom_sub = rospy.Subscriber('/odom_trans', Odometry, odom_cb)

if __name__ == '__main__':
  try:
    print_publisher()
  except rospy.ROSInterruptException:
    pass