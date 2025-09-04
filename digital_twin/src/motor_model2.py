#!/usr/bin/env python3

import rospy
import numpy as np
from scipy import signal
from std_msgs.msg import Float32
from std_msgs.msg import Int16

# Motor parameters matlab
'''
R = 0.06 # Resistance in Ohms
Kt = 40.5  # Torque constant
Jeq = 359.2917  # Equivalent inertia
beq = 3.1 # Equivalent damping
Kb = 0.574  # Back EMF constant

R = 0.0493  # Resistance in Ohms
Kt = 0.574  # Torque constant
Jeq = 9.1821*1.3  # Equivalent inertia
beq = 1.5 # Equivalent damping
Kb = 0.0018  # Back EMF constant
'''
R = 0.0493  # Resistance in Ohms
Kt = 0.574  # Torque constant
Jeq =14.1263 * 2  # Equivalent inertia
beq = 0.14429# Equivalent damping
Kb = 0.0018   # Back EMF constant
V_input = 11  # Input voltage

# Define the transfer function numerator and denominator
# Transfer function: θ̇(s)/Ea(s) = 1 / [(R/Kt) * (s^2 * Jeq + s * beq) + s * Kb]
num = [1]
den = [(R/Kt) * Jeq, (R/Kt) * beq + Kb, 0]  # Coefficients of s^2, s, and s^0
system = signal.TransferFunction(num, den)

# Define the time range for the simulation (1 second with 1000 points)
global_time = np.linspace(0, 1  , 1000)

# Function to map PWM (0-255) to voltage (0-10.5)
def pwm_to_voltage(pwm):
    voltage = (-1.535) + (0.0968 * pwm) - (0.0002 * pwm**2)
    if voltage < 0 :
        voltage = 0
    return voltage

# Callback function for the PWM subscriber
def pwm_callback(msg):
    pwm_value = msg.data
    voltage = pwm_to_voltage(pwm_value)
    rospy.loginfo(f"Received PWM2: {pwm_value}, Voltage2: {voltage}")

    # Simulate the motor response to the input voltage
    _, y_step = signal.step(system, T=global_time)  # Use the global 'global_time'
    y_step *= voltage  # Scale response by input voltage
    
    # Get the final angular velocity (rad/s) and convert to RPM
    omega_final = y_step[-1]
    rpm = (omega_final * 60) / (2 * np.pi)  # Convert rad/s to RPM
    
    # Publish the RPM value
    rpmm=rpm*100
    rpm_pub.publish(rpm)
    rospy.loginfo(f"Published RPM2: {rpm:.2f}")

if __name__ == '__main__':
    # Initialize the ROS node
    rospy.init_node('pwm_to_rpm_converter2', anonymous=True)

    # Create a publisher to publish the RPM
    rpm_pub = rospy.Publisher('rpm_topic2', Float32, queue_size=10)

    # Subscribe to the PWM topic (change 'pwm' to your actual topic name)
    rospy.Subscriber('pwm2', Int16, pwm_callback)

    # Keep the node running
    rospy.spin()
