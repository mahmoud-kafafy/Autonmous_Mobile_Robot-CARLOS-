#include "slros_initialize.h"

ros::NodeHandle * SLROSNodePtr;
const std::string SLROSNodeName = "pp_controller_2020a";

// For Block pp_controller_2020a/Subscribe1
SimulinkSubscriber<std_msgs::Bool, SL_Bus_pp_controller_2020a_std_msgs_Bool> Sub_pp_controller_2020a_257;

// For Block pp_controller_2020a/Subscribe2
SimulinkSubscriber<nav_msgs::Odometry, SL_Bus_pp_controller_2020a_nav_msgs_Odometry> Sub_pp_controller_2020a_285;

// For Block pp_controller_2020a/Command Velocity Publisher/Publish2
SimulinkPublisher<geometry_msgs::Twist, SL_Bus_pp_controller_2020a_geometry_msgs_Twist> Pub_pp_controller_2020a_226;

void slros_node_init(int argc, char** argv)
{
  ros::init(argc, argv, SLROSNodeName);
  SLROSNodePtr = new ros::NodeHandle();
}

