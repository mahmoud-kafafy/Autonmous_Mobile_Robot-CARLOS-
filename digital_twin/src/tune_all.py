#!/usr/bin/env python3

import rospy
import numpy as np
from scipy import signal
from scipy.optimize import minimize
from std_msgs.msg import Float32
from std_msgs.msg import Int16

R = 0.0493  # Resistance in Ohms
Kt = 0.574  # Torque constant
Jeq = 11.6763  # Equivalent inertia
beq = 1.7901  # Equivalent damping
Kb = 0.0018  # Back EMF constant
# Define the time range for the simulation (1 second with 1000 points)
global_time = np.linspace(0, 1, 1000)

# Global variables
vel_count_data = []
pwm_value = None

# Function to map PWM (0-255) to voltage (0-10.5)
def pwm_to_voltage(pwm):
    voltage = (pwm / 255.0) * 10.5
    return voltage

# Function to simulate motor response and compute RPM
def simulate_motor_response(params, voltage):
    R, Kt, Jeq, beq, Kb = params
    num = [1]
    den = [(R / Kt) * Jeq, (R / Kt) * beq + Kb, 0]  # Coefficients of s^2, s, and s^0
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
def error_function(params):
    # Unpack parameters
    R, Kt, Jeq, beq, Kb = params
    
    # Calculate the total error
    total_error = 0
    for pwm_val, measured_rpm in vel_count_data:
        voltage = pwm_to_voltage(pwm_val)
        simulated_rpm = simulate_motor_response(params, voltage)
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
        initial_guess = [R, Kt, Jeq, beq, Kb]  # Use current values as the initial guess
        bounds = [(0, None), (0, None), (1e-6, None), (1e-6, None), (0, None)]  # Bounds for each parameter
        result = minimize(error_function, initial_guess, method='Nelder-Mead', bounds=bounds)
        optimized_params = result.x  # Unpack the optimized parameters
        
        rospy.loginfo(f"Optimized Parameters: R: {optimized_params[0]:.4f}, Kt: {optimized_params[1]:.4f}, "
                      f"Jeq: {optimized_params[2]:.4f}, beq: {optimized_params[3]:.4f}, "
                      f"Kb: {optimized_params[4]:.4f}, Success: {result.success}, Message: {result.message}")

        # Use the optimized parameters to simulate motor response
        voltage = pwm_to_voltage(pwm_value)
        rpm = simulate_motor_response(optimized_params, voltage)

        # Publish the RPM value
        rpm_pub.publish(rpm)
        rospy.loginfo(f"Published Simulated RPM: {rpm:.2f}")

if __name__ == '__main__':
    # Initialize the ROS node
    rospy.init_node('pwm_to_rpm_converter', anonymous=True)

    # Create a publisher to publish the simulated RPM
    rpm_pub = rospy.Publisher('simulated_rpm_topic', Float32, queue_size=10)

    # Subscribe to the PWM topic
    rospy.Subscriber('pwm2', Int16, pwm_callback)

    # Subscribe to the vel_count topic
    rospy.Subscriber('vel_count2', Float32, vel_count_callback)

    # Keep the node running
    rospy.spin()
