#!/usr/bin/env python3

import rospy
import numpy as np
from scipy import signal
from scipy.optimize import minimize
from std_msgs.msg import Float32
from std_msgs.msg import Int16
'''
# Motor parameters (initial guess for Jeq)
R = 0.0493  # Resistance in Ohms
Kt = 0.574  # Torque constant
Jeq = 20  # Initial guess for Equivalent inertia
beq = 1.5  # Equivalent damping
Kb = 0.0018  # Back EMF constant
######################################
R = 0.06 # Resistance in Ohms
Kt = 40.5  # Torque constant
Jeq = 127  # Equivalent inertia
beq = 3.1 # Equivalent damping
Kb = 0.574  # Back EMF constant
'''
# Motor parameters
R = 0.0493  # Resistance in Ohms
Kt = 0.574  # Torque constant
Jeq = 12.039 # Equivalent inertia
beq = 0.14429 # Equivalent damping
Kb = 0.0018  # Back EMF constant


# Define the time range for the simulation (1 second with 1000 points)
global_time = np.linspace(0, 0.5, 1000)

# Global variables
vel_count_data = []
pwm_value = None

# Function to map PWM (0-255) to voltage (0-10.5)
def pwm_to_voltage(pwm):
    voltage = (-1.535) + (0.0968 * pwm) - (0.0002 * pwm**2)
    if voltage < 0 :
        voltage = 0
    return voltage

# Function to simulate motor response and compute RPM
def simulate_motor_response(Jeq, voltage):
    num = [1]
    den = [(R/Kt) * Jeq, (R/Kt) * beq + Kb, 0]  # Coefficients of s^2, s, and s^0
    if den[0] == 0:  # Avoid division by zero
        den[0] = 1e-6
    
    # Define the system and check its response
    system = signal.TransferFunction(num, den)
    _, y_step = signal.step(system, T=global_time)
    
    # Scale response by input voltage
    y_step *= voltage
    
    # Get the final angular velocity (rad/s) and convert to RPM
    omega_final = y_step[-1]
    rpm = (omega_final * 60) / (2 * np.pi)  # Convert rad/s to RPM
    return rpm

# Error function to minimize (difference between true and simulated RPM)
def error_function(Jeq_array):
    Jeq = Jeq_array[0]  # Unpack scalar value from array
    
    # Calculate the total error
    total_error = 0
    for pwm_val, measured_rpm in vel_count_data:
        voltage = pwm_to_voltage(pwm_val)
        simulated_rpm = simulate_motor_response(Jeq, voltage)
        total_error += (measured_rpm - simulated_rpm) ** 2  # Squared error
    
    return total_error

# Callback function for the PWM data
def pwm_callback(msg):
    global pwm_value
    pwm_value = msg.data

# Callback function for the measured velocity data
def vel_count_callback(msg):
    global vel_count_data, pwm_value
    # Assume msg.data is the measured RPM
    measured_rpm = msg.data
    
    if pwm_value is not None:
        vel_count_data.append((pwm_value, measured_rpm))
    
    # Trigger optimization after accumulating 700 data points
    if len(vel_count_data) >= 700:
        rospy.loginfo("Triggering optimization.")
        result = minimize(error_function, [Jeq], method='Nelder-Mead', bounds=[(1e-6, None)])
        optimal_Jeq = result.x[0]  # Unpack the scalar optimized Jeq
        
        rospy.loginfo(f"Optimized Jeq: {optimal_Jeq:.4f}, Optimization Success: {result.success}, Message: {result.message}")

        # Use the optimized Jeq to simulate motor response
        voltage = pwm_to_voltage(pwm_value)
        rpm = simulate_motor_response(optimal_Jeq, voltage)

        # Publish the RPM value
        rpm_pub.publish(rpm)
        rospy.loginfo(f"Published Simulated RPM: {rpm:.2f}")

if __name__ == '__main__':
    # Initialize the ROS node
    rospy.init_node('pwm_to_rpm_converter', anonymous=True)

    # Create a publisher to publish the simulated RPM
    rpm_pub = rospy.Publisher('simulated_rpm_topic', Float32, queue_size=10)

    # Subscribe to the PWM topic
    rospy.Subscriber('pwm', Int16, pwm_callback)

    # Subscribe to the vel_count topic
    rospy.Subscriber('vel_count', Float32, vel_count_callback)

    # Keep the node running
    rospy.spin()
