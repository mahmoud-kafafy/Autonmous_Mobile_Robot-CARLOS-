#ifndef _SLROS_INITIALIZE_H_
#define _SLROS_INITIALIZE_H_

#include "slros_busmsg_conversion.h"
#include "slros_generic.h"
#include "pp_controller_2020a_types.h"

extern ros::NodeHandle * SLROSNodePtr;
extern const std::string SLROSNodeName;

// For Block pp_controller_2020a/Subscribe1
extern SimulinkSubscriber<std_msgs::Bool, SL_Bus_pp_controller_2020a_std_msgs_Bool> Sub_pp_controller_2020a_257;

// For Block pp_controller_2020a/Subscribe2
extern SimulinkSubscriber<nav_msgs::Odometry, SL_Bus_pp_controller_2020a_nav_msgs_Odometry> Sub_pp_controller_2020a_285;

// For Block pp_controller_2020a/Command Velocity Publisher/Publish2
extern SimulinkPublisher<geometry_msgs::Twist, SL_Bus_pp_controller_2020a_geometry_msgs_Twist> Pub_pp_controller_2020a_226;

void slros_node_init(int argc, char** argv);

#endif
