#!/usr/bin/env python3

import rospy
import tensorflow as tf
import numpy as np
from std_msgs.msg import Float32, Int16
from sklearn.preprocessing import MinMaxScaler
import joblib  # for loading scaler files if needed

# Load the trained model and scalers
model = tf.keras.models.load_model('/home/mahmoudkafafy/catkin_ws_carlos7/src/digital_twin/src/dc_motor_model_new2.h5')  # Replace with the model file path
scaler_X = joblib.load('/home/mahmoudkafafy/catkin_ws_carlos7/src/digital_twin/src/scaler_X_new3.save')  # Replace with the scaler file path
scaler_y = joblib.load('/home/mahmoudkafafy/catkin_ws_carlos7/src/digital_twin/src/scaler_y_new3.save')  # Replace with the scaler file path

def pwm_callback(msg):
    # Get PWM value from the message
    pwm_input = np.array([[msg.data]])

    # Scale PWM input
    pwm_input_scaled = scaler_X.transform(pwm_input)

    # Predict RPM (scaled)
    rpm_pred_scaled = model.predict(pwm_input_scaled)

    # Inverse transform to get RPM in original scale
    rpm_pred = scaler_y.inverse_transform(rpm_pred_scaled)

    # Publish the RPM prediction
    rpm_pub.publish(Float32(rpm_pred[0][0]))  # Publish as a single float value

# Initialize the ROS node
rospy.init_node('dc_motor_model_node2')

# Create a subscriber for the 'pwm' topic
rospy.Subscriber('pwm2', Float32, pwm_callback)

# Create a publisher for the 'rpm' topic
rpm_pub = rospy.Publisher('rpm_topic2', Float32, queue_size=10)

# Keep the node running
rospy.spin()