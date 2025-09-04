#!/usr/bin/env python3

import rospy
import numpy as np
from scipy import signal
from std_msgs.msg import Float32
from std_msgs.msg import Int16
import time

# Motor parameters
R = 0.0493  # Resistance in Ohms
Kt = 0.574  # Torque constant
Jeq = 12.039 * 3.5  # Equivalent inertia
beq = 0.14429  # Equivalent damping
Kb = 0.0018  # Back EMF constant

# Sampling time (discrete time step for simulation)
sampling_time = 0.01  # 10 ms

# Continuous transfer function: θ̇(s)/Ea(s) = 1 / [(R/Kt) * (s^2 * Jeq + s * beq) + s * Kb]
num = [1]
den = [(R/Kt) * Jeq, (R/Kt) * beq + Kb, 0]  # Coefficients of s^2, s, and s^0
system_continuous = signal.TransferFunction(num, den)

# Convert the continuous system to discrete with zero-order hold (ZOH)
system_discrete = system_continuous.to_discrete(sampling_time, method='zoh')

# Initialize previous state (match system order to discrete denominator)
prev_state = np.zeros(len(system_discrete.den) - 1)

# Function to map PWM (0-255) to voltage (0-10.5)
def pwm_to_voltage(pwm):
    # Polynomial relationship to convert PWM to voltage
    voltage = (-1.535) + (0.0968 * pwm) - (0.0002 * pwm**2)
    # Ensure the voltage is non-negative
    if voltage < 0:
        voltage = 0
    return voltage

# Callback function for the PWM subscriber
def pwm_callback(msg):
    global prev_state

    # Get PWM value and convert to voltage
    pwm_value = msg.data
    voltage = pwm_to_voltage(pwm_value)
    rospy.loginfo(f"Received PWM: {pwm_value}, Voltage: {voltage:.2f}")

    # Simulate the motor response to the input voltage
    t, y_out, prev_state = signal.dlsim(system_discrete, [voltage], x0=prev_state)

    # Get the final angular velocity (rad/s)
    omega_final = y_out[-1][0]

    # Convert angular velocity (rad/s) to RPM
    rpm = (omega_final * 60) / (2 * np.pi)  # rad/s to RPM
    rospy.loginfo(f"Final Angular Velocity (rad/s): {omega_final:.2f}, RPM: {rpm:.2f}")

    # Publish the RPM value
    rpm_pub.publish(rpm)

if __name__ == '__main__':
    # Initialize the ROS node
    rospy.init_node('pwm_to_rpm_converter', anonymous=True)

    # Create a publisher to publish the RPM
    rpm_pub = rospy.Publisher('rpm_topic', Float32, queue_size=10)

    # Subscribe to the PWM topic (change 'pwm' to your actual topic name)
    rospy.Subscriber('pwm', Int16, pwm_callback)

    # Keep the node running
    rospy.spin()
