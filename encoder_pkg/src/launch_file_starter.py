#!/usr/bin/env python3

import rospy
from std_msgs.msg import Int16
import subprocess
import os
import time


# Global variables to hold the process IDs
imu_process = None
localization_process = None


# Global variable to hold the process ID
pure_pursuit_process = None
    # Initialize both variables before the conditional block
control_process = None
lidar_process = None
def number_callback(msg):
    global imu_process, localization_process
    global pure_pursuit_process
    global control_process
    global lidar_process

    # Check if the received number matches the specific number
    if msg.data == 1:
        # If already running, do nothing
        if imu_process is not None and imu_process.poll() is None:
            return
        # Execute the launch files
        imu_process = subprocess.Popen(["roslaunch", "encoder_pkg", "imu_encoders.launch"])
       
    elif msg.data == 2:
        if localization_process is not None and localization_process.poll() is None:
            return
        if control_process is not None and control_process.poll() is None:
            return
        #if lidar_process is not None and lidar_process.poll() is None:
            #return
        # If a different number is published (e.g., 10), launch another file
       # lidar_process = subprocess.Popen(["roslaunch", "encoder_pkg", "hdl.launch"])   

        # Introduce a delay of 2 seconds
       # time.sleep(2)
        localization_process = subprocess.Popen(["roslaunch", "encoder_pkg", "localization.launch"])
        time.sleep(2)
        control_process = subprocess.Popen(["roslaunch", "lab_4", "carlos.launch"])   

        # Introduce a delay of 2 seconds

    elif msg.data == 3:
        #if Control_process is not None and Control_process.poll() is None:
        #    return
        if pure_pursuit_process is not None and pure_pursuit_process.poll() is None:
            return
        # Get the absolute path to the executable
        executable_path = os.path.expanduser("~/catkin_ws_simulink7/devel/lib/pure_pursuit/pure_pursuit")
        # Launch the process
        pure_pursuit_process = subprocess.Popen([executable_path])

         
    elif msg.data == 0:
        # If processes are running, terminate them
        if imu_process is not None and imu_process.poll() is None:
            print("Terminating imu_process")
            imu_process.terminate()
        if localization_process is not None and localization_process.poll() is None:
            print("Terminating localization_process")
            localization_process.terminate()
        if control_process is not None and control_process.poll() is None:
            print("Terminating Control_process")
            control_process.terminate()

        # Reset all process variables to None
        imu_process = None
        localization_process = None
        control_process = None
        pure_pursuit_process = None

def main():
    rospy.init_node('launch_on_number_node', anonymous=True)
    
    # Subscribe to the topic where the specific number will be sent
    rospy.Subscriber('/start_robot', Int16, number_callback)    
    
    rospy.spin()

if __name__ == '__main__':
    main()
