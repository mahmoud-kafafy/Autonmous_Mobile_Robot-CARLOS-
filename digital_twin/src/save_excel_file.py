#!/usr/bin/env python3

import rospy
from std_msgs.msg import Float32  # All data are Float32
import pandas as pd
import numpy as np  # Import numpy for NaN handling

# Initialize lists to store the data for each topic
vel_count_data = []
vel_count2_data = []
pwm_data = []
pwm2_data = []
data_limit = 1300  # Number of data points to collect

# Define callback functions for each topic
def vel_count_callback(data):
    if len(vel_count_data) < data_limit:
        rospy.loginfo("Received vel_count data: %f", data.data)
        # Directly log the sign of the data
        vel_count_data.append(data.data)

def vel_count2_callback(data):
    if len(vel_count2_data) < data_limit:
        rospy.loginfo("Received vel_count2 data: %f", data.data)
        vel_count2_data.append(data.data)

def pwm_callback(data):
    if len(pwm_data) < data_limit:
        rospy.loginfo("Received pwm data: %f", data.data)
        pwm_data.append(data.data)

def pwm2_callback(data):
    if len(pwm2_data) < data_limit:
        rospy.loginfo("Received pwm2 data: %f", data.data)
        pwm2_data.append(data.data)

def main():
    # Initialize the ROS node
    rospy.init_node('data_collector', anonymous=True)

    # Subscribe to the desired ROS topics
    rospy.Subscriber('mod_pwm', Float32, pwm_callback)
    rospy.Subscriber('mod_pwm2', Float32, pwm2_callback)  # Corrected topic name
    rospy.Subscriber('mod_vel_count', Float32, vel_count_callback)
    rospy.Subscriber('mod_vel_count2', Float32, vel_count2_callback)  # Corrected topic name
    
    # Set the loop rate
    rate = rospy.Rate(10)  # Adjust frequency as needed

    # Keep the node running until data limit is reached
    while (len(vel_count_data) < data_limit or len(vel_count2_data) < data_limit or
           len(pwm_data) < data_limit or len(pwm2_data) < data_limit):
        try:
            rate.sleep()
        except rospy.ROSInterruptException:
            rospy.loginfo("ROSInterruptException caught. Exiting loop.")
            break

    # Log the collected data lengths
    rospy.loginfo("Collected Data Lengths: Vel Count: %d, Vel Count 2: %d, PWM: %d, PWM2: %d", 
                  len(vel_count_data), len(vel_count2_data), len(pwm_data), len(pwm2_data))

    # After shutting down, save the data to an Excel file
    max_length = max(len(vel_count_data), len(vel_count2_data), len(pwm_data), len(pwm2_data))
    
    # Pad the lists with NaN or any other placeholder
    vel_count_data.extend([np.nan] * (max_length - len(vel_count_data)))
    vel_count2_data.extend([np.nan] * (max_length - len(vel_count2_data)))
    pwm_data.extend([np.nan] * (max_length - len(pwm_data)))
    pwm2_data.extend([np.nan] * (max_length - len(pwm2_data)))

    # Create a DataFrame with multiple columns
    df = pd.DataFrame({
        'Velocity Count': vel_count_data,
        'Velocity Count 2': vel_count2_data,
        'PWM': pwm_data,
        'PWM2': pwm2_data,
    })

    # Log the DataFrame to check if it's created correctly
    rospy.loginfo("DataFrame created successfully:")
    rospy.loginfo(df)

    # Save to Excel file
    try:
        df.to_excel('/home/mahmoudkafafy/new_control.xlsx', index=False)
        rospy.loginfo("Data collection complete. Data saved to 'new_control.xlsx'.")
    except Exception as e:
        rospy.logerr("Failed to save Excel file: %s", e)


if __name__ == '__main__':
    main()
