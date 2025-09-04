//
// File: pp_controller_2020a_types.h
//
// Code generated for Simulink model 'pp_controller_2020a'.
//
// Model version                  : 1.7
// Simulink Coder version         : 9.9 (R2023a) 19-Nov-2022
// C/C++ source code generated on : Fri Apr 19 12:10:48 2024
//
// Target selection: ert.tlc
// Embedded hardware selection: Intel->x86-64 (Linux 64)
// Code generation objectives: Unspecified
// Validation result: Not run
//
#ifndef RTW_HEADER_pp_controller_2020a_types_h_
#define RTW_HEADER_pp_controller_2020a_types_h_
#include "rtwtypes.h"
#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Vector3_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Vector3_

// MsgType=geometry_msgs/Vector3
struct SL_Bus_pp_controller_2020a_geometry_msgs_Vector3
{
  real_T X;
  real_T Y;
  real_T Z;
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Twist_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Twist_

// MsgType=geometry_msgs/Twist
struct SL_Bus_pp_controller_2020a_geometry_msgs_Twist
{
  // MsgType=geometry_msgs/Vector3
  SL_Bus_pp_controller_2020a_geometry_msgs_Vector3 Linear;

  // MsgType=geometry_msgs/Vector3
  SL_Bus_pp_controller_2020a_geometry_msgs_Vector3 Angular;
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_std_msgs_Bool_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_std_msgs_Bool_

// MsgType=std_msgs/Bool
struct SL_Bus_pp_controller_2020a_std_msgs_Bool
{
  boolean_T Data;
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_ros_time_Time_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_ros_time_Time_

// MsgType=ros_time/Time
struct SL_Bus_pp_controller_2020a_ros_time_Time
{
  real_T Sec;
  real_T Nsec;
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_ROSVariableLengthArrayInfo_
#define DEFINED_TYPEDEF_FOR_SL_Bus_ROSVariableLengthArrayInfo_

struct SL_Bus_ROSVariableLengthArrayInfo
{
  uint32_T CurrentLength;
  uint32_T ReceivedLength;
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_std_msgs_Header_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_std_msgs_Header_

// MsgType=std_msgs/Header
struct SL_Bus_pp_controller_2020a_std_msgs_Header
{
  uint32_T Seq;

  // MsgType=ros_time/Time
  SL_Bus_pp_controller_2020a_ros_time_Time Stamp;

  // PrimitiveROSType=string:IsVarLen=1:VarLenCategory=data:VarLenElem=FrameId_SL_Info:TruncateAction=warn 
  uint8_T FrameId[128];

  // IsVarLen=1:VarLenCategory=length:VarLenElem=FrameId
  SL_Bus_ROSVariableLengthArrayInfo FrameId_SL_Info;
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Point_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Point_

// MsgType=geometry_msgs/Point
struct SL_Bus_pp_controller_2020a_geometry_msgs_Point
{
  real_T X;
  real_T Y;
  real_T Z;
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Quaternion_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Quaternion_

// MsgType=geometry_msgs/Quaternion
struct SL_Bus_pp_controller_2020a_geometry_msgs_Quaternion
{
  real_T X;
  real_T Y;
  real_T Z;
  real_T W;
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Pose_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_Pose_

// MsgType=geometry_msgs/Pose
struct SL_Bus_pp_controller_2020a_geometry_msgs_Pose
{
  // MsgType=geometry_msgs/Point
  SL_Bus_pp_controller_2020a_geometry_msgs_Point Position;

  // MsgType=geometry_msgs/Quaternion
  SL_Bus_pp_controller_2020a_geometry_msgs_Quaternion Orientation;
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_PoseWithCovariance_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_geometry_msgs_PoseWithCovariance_

// MsgType=geometry_msgs/PoseWithCovariance
struct SL_Bus_pp_controller_2020a_geometry_msgs_PoseWithCovariance
{
  // MsgType=geometry_msgs/Pose
  SL_Bus_pp_controller_2020a_geometry_msgs_Pose Pose;
  real_T Covariance[36];
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_TwistWithCovariance_dhivw7_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_TwistWithCovariance_dhivw7_

// MsgType=geometry_msgs/TwistWithCovariance
struct SL_Bus_pp_controller_2020a_TwistWithCovariance_dhivw7
{
  // MsgType=geometry_msgs/Twist
  SL_Bus_pp_controller_2020a_geometry_msgs_Twist Twist;
  real_T Covariance[36];
};

#endif

#ifndef DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_nav_msgs_Odometry_
#define DEFINED_TYPEDEF_FOR_SL_Bus_pp_controller_2020a_nav_msgs_Odometry_

// MsgType=nav_msgs/Odometry
struct SL_Bus_pp_controller_2020a_nav_msgs_Odometry
{
  // MsgType=std_msgs/Header
  SL_Bus_pp_controller_2020a_std_msgs_Header Header;

  // PrimitiveROSType=string:IsVarLen=1:VarLenCategory=data:VarLenElem=ChildFrameId_SL_Info:TruncateAction=warn 
  uint8_T ChildFrameId[128];

  // IsVarLen=1:VarLenCategory=length:VarLenElem=ChildFrameId
  SL_Bus_ROSVariableLengthArrayInfo ChildFrameId_SL_Info;

  // MsgType=geometry_msgs/PoseWithCovariance
  SL_Bus_pp_controller_2020a_geometry_msgs_PoseWithCovariance Pose;

  // MsgType=geometry_msgs/TwistWithCovariance
  SL_Bus_pp_controller_2020a_TwistWithCovariance_dhivw7 Twist;
};

#endif

#ifndef struct_ros_slroscpp_internal_block_P_T
#define struct_ros_slroscpp_internal_block_P_T

struct ros_slroscpp_internal_block_P_T
{
  boolean_T matlabCodegenIsDeleted;
  int32_T isInitialized;
  boolean_T isSetupComplete;
};

#endif                                // struct_ros_slroscpp_internal_block_P_T

#ifndef struct_ros_slroscpp_internal_block_S_T
#define struct_ros_slroscpp_internal_block_S_T

struct ros_slroscpp_internal_block_S_T
{
  boolean_T matlabCodegenIsDeleted;
  int32_T isInitialized;
  boolean_T isSetupComplete;
};

#endif                                // struct_ros_slroscpp_internal_block_S_T

#ifndef struct_cell_wrap_pp_controller_2020a_T
#define struct_cell_wrap_pp_controller_2020a_T

struct cell_wrap_pp_controller_2020a_T
{
  uint32_T f1[8];
};

#endif                                // struct_cell_wrap_pp_controller_2020a_T

#ifndef struct_nav_slalgs_internal_PurePursu_T
#define struct_nav_slalgs_internal_PurePursu_T

struct nav_slalgs_internal_PurePursu_T
{
  int32_T isInitialized;
  cell_wrap_pp_controller_2020a_T inputVarSize[2];
  real_T MaxAngularVelocity;
  real_T LookaheadDistance;
  real_T DesiredLinearVelocity;
  real_T ProjectionPoint[2];
  real_T ProjectionLineIndex;
  real_T LookaheadPoint[2];
  real_T LastPose[3];
  real_T WaypointsInternal[22];
};

#endif                                // struct_nav_slalgs_internal_PurePursu_T

// Parameters (default storage)
typedef struct P_pp_controller_2020a_T_ P_pp_controller_2020a_T;

// Forward declaration for rtModel
typedef struct tag_RTM_pp_controller_2020a_T RT_MODEL_pp_controller_2020a_T;

#endif                               // RTW_HEADER_pp_controller_2020a_types_h_

//
// File trailer for generated code.
//
// [EOF]
//
