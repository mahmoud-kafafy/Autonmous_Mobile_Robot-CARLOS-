cmake_minimum_required(VERSION 2.8.3)

project(carlos)

find_package(catkin REQUIRED COMPONENTS
  gazebo_ros
  geometry_msgs
  rospy
  rviz
  std_msgs
  tf
  urdf
  xacro
  message_generation
)

# Generate added messages and services with any dependencies listed here
 generate_messages(
   DEPENDENCIES
   geometry_msgs
   std_msgs
 )

catkin_package()

find_package(roslaunch)

foreach(dir config launch meshes urdf)
	install(DIRECTORY ${dir}/
		DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}/${dir})
endforeach(dir)
