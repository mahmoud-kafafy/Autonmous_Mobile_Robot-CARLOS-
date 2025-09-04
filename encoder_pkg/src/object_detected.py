#!/usr/bin/env python3

import rospy
from std_msgs.msg import Bool

def talker():
    pub = rospy.Publisher('detected_object', Bool, queue_size=10)
    rospy.init_node('talker', anonymous=True)
    rate = rospy.Rate(10) # 10hz
    while not rospy.is_shutdown():
        ob= True
        pub.publish(ob)
    rospy.spin()
    rate.sleep()
if __name__ == '__main__':
    talker()