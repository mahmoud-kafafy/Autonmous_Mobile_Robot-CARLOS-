#!/usr/bin/env python3
import rospy
import tf2_ros
from geometry_msgs.msg import PoseStamped, TransformStamped, Pose
from nav_msgs.msg import Odometry
from tf2_geometry_msgs import do_transform_pose
import math

new_odom = Odometry()
pose_frame2 = PoseStamped()
pos_msg = Pose()
theta = 0.0

def quaternion_to_euler(x, y, z, w):
    t0 = +2.0 * (w * x + y * z)
    t1 = +1.0 - 2.0 * (x * x + y * y)
    roll = math.atan2(t0, t1)
    t2 = +2.0 * (w * y - z * x)
    t2 = +1.0 if t2 > +1.0 else t2
    t2 = -1.0 if t2 < -1.0 else t2
    pitch = math.asin(t2)
    t3 = +2.0 * (w * z + x * y)
    t4 = +1.0 - 2.0 * (y * y + z * z)
    yaw = math.atan2(t3, t4)
    return [yaw, pitch, roll]

def transform_odometry(odom_msg):
    global new_odom, pose_frame2
    
    try:
        # Create a PoseStamped from the odometry pose in frame1
        pose_frame1 = PoseStamped()
        pose_frame1.header = odom_msg.header
        pose_frame1.pose = odom_msg.pose.pose

        # Perform static transformation (replace this with your actual static transform)
        static_transform = TransformStamped()
        static_transform.header.stamp = rospy.Time.now()
        static_transform.header.frame_id = "odom"
        static_transform.child_frame_id = "odom_trans"

        # Define the static translation and rotation (example values)
        static_transform.transform.translation.x = 0.08*math.cos(theta)  # Replace with actual values
        static_transform.transform.translation.y = 0.08*math.sin(theta)
        static_transform.transform.translation.z = 0.0
        static_transform.transform.rotation.x = 0.0
        static_transform.transform.rotation.y = 0.0
        static_transform.transform.rotation.z = 0.0
        static_transform.transform.rotation.w = 1.0  # Identity quaternion (no rotation)

        # Apply the static transformation to the pose
        pose_frame2 = do_transform_pose(pose_frame1, static_transform)
        
        # Set the header (time and frame_id)
        new_odom.header.stamp = pose_frame2.header.stamp
        new_odom.header.frame_id = pose_frame2.header.frame_id

        # Set the child_frame_id (usually the frame of the robot/base)
        new_odom.child_frame_id = "wheel_axis"  # Replace with your child frame

        # Set the pose (copy from PoseStamped)
        new_odom.pose.pose = pose_frame2.pose

        # Set the twist (optional, if you don't have velocity data, leave it as zero)
        new_odom.twist.twist.linear.x = 0.0
        new_odom.twist.twist.linear.y = 0.0
        new_odom.twist.twist.linear.z = 0.0
        new_odom.twist.twist.angular.x = 0.0
        new_odom.twist.twist.angular.y = 0.0
        new_odom.twist.twist.angular.z = 0.0

        # rospy.loginfo("Transformed pose in frame2: %s", pose_frame2.pose)

        # You can publish the transformed pose or odometry if needed

    except Exception as e:
        rospy.logwarn("Error applying static transform: %s", e)


#Callback function which is called when a new message of type Pose is received by the subscriber
def callback_Act_Pos(data):
  global pos_msg	#Identify msg variable created as global variable
  global sub1		#Identify a subscriber as global variable
  global theta

  msg = data
  pos_msg.position.x = round(msg.pose.pose.position.x, 4)		#Round the value of x to 4 decimal places
  pos_msg.position.y = round(msg.pose.pose.position.y, 4)		#Round the value of y to 4 decimal places
  pos_msg.position.z = round(msg.pose.pose.position.z, 4)		#Round the value of y to 4 decimal places
  pos_msg.orientation.x = round(msg.pose.pose.orientation.x, 4)	#Round the value of theta to 4 decimal places
  pos_msg.orientation.y = round(msg.pose.pose.orientation.y, 4)	#Round the value of theta to 4 decimal places
  pos_msg.orientation.z = round(msg.pose.pose.orientation.z, 4)	#Round the value of theta to 4 decimal places
  pos_msg.orientation.w = round(msg.pose.pose.orientation.w, 4)	#Round the value of theta to 4 decimal places
  [yaw, pitch, roll] = quaternion_to_euler(pos_msg.orientation.x, pos_msg.orientation.y, pos_msg.orientation.z, pos_msg.orientation.w)
  theta = yaw
  
sub1 = rospy.Subscriber('/odom_trans', Odometry, callback_Act_Pos) 

def trans_odom_publisher():
    rospy.init_node('odom_transform_static_node')
    # New odometry publisher
    pub = rospy.Publisher('/odom_trans',Odometry,queue_size=10)
    pub2 = rospy.Publisher('/pose_trans',PoseStamped,queue_size=10)
        
    # Publish rate
    rate = rospy.Rate(10)
    
    while not rospy.is_shutdown():
        pub.publish(new_odom)
        pub2.publish(pose_frame2)
        rate.sleep()

# Subscribe to the odometry topic (replace '/odom' with your actual topic)
# sub = rospy.Subscriber('/odom', Odometry, transform_odometry)
sub = rospy.Subscriber('/odometry/filtered', Odometry, transform_odometry)

if __name__ == '__main__':
    trans_odom_publisher()
