//
// File: pp_controller_2020a.h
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
#ifndef RTW_HEADER_pp_controller_2020a_h_
#define RTW_HEADER_pp_controller_2020a_h_
#include "rtwtypes.h"
#include "rtw_continuous.h"
#include "rtw_solver.h"
#include "slros_initialize.h"
#include "pp_controller_2020a_types.h"

extern "C"
{

#include "rt_nonfinite.h"

}

extern "C"
{

#include "rtGetNaN.h"

}

#include <stddef.h>

// Macros for accessing real-time model data structure
#ifndef rtmGetErrorStatus
#define rtmGetErrorStatus(rtm)         ((rtm)->errorStatus)
#endif

#ifndef rtmSetErrorStatus
#define rtmSetErrorStatus(rtm, val)    ((rtm)->errorStatus = (val))
#endif

#ifndef rtmStepTask
#define rtmStepTask(rtm, idx)          ((rtm)->Timing.TaskCounters.TID[(idx)] == 0)
#endif

#ifndef rtmGetStopRequested
#define rtmGetStopRequested(rtm)       ((rtm)->Timing.stopRequestedFlag)
#endif

#ifndef rtmSetStopRequested
#define rtmSetStopRequested(rtm, val)  ((rtm)->Timing.stopRequestedFlag = (val))
#endif

#ifndef rtmGetStopRequestedPtr
#define rtmGetStopRequestedPtr(rtm)    (&((rtm)->Timing.stopRequestedFlag))
#endif

#ifndef rtmTaskCounter
#define rtmTaskCounter(rtm, idx)       ((rtm)->Timing.TaskCounters.TID[(idx)])
#endif

// Block signals (default storage)
struct B_pp_controller_2020a_T {
  SL_Bus_pp_controller_2020a_nav_msgs_Odometry In1;// '<S11>/In1'
  SL_Bus_pp_controller_2020a_nav_msgs_Odometry b_varargout_2;
  SL_Bus_pp_controller_2020a_geometry_msgs_Twist BusAssignment1;// '<S2>/Bus Assignment1' 
  real_T eul[3];
  real_T TmpSignalConversionAtPurePu[3];
  boolean_T b[22];
  real_T Subtract[2];                  // '<S1>/Subtract'
  real_T dv[2];
  real_T rtb_Subtract_m[2];
  real_T dv1[2];
  real_T refPt[2];
  int8_T tmp_data[11];
  boolean_T bv[11];
  real_T aSinInput;
  real_T i_data;
  real_T x_data;
  real_T minDistance;
  real_T dist;
  real_T lookaheadIdx;
  real_T y_data;
  real_T y_data_c;
  real_T lookaheadEndPt_idx_0;
  real_T eul_tmp;
  real_T eul_tmp_k;
  real_T eul_tmp_c;
  real_T eul_tmp_b;
  real_T b_idx_0;
  real_T alpha;
  real_T v12;
  real_T v12_p;
  real_T scale;
  real_T absxk;
  SL_Bus_pp_controller_2020a_std_msgs_Bool In1_j;// '<S10>/In1'
};

// Block states (default storage) for system '<Root>'
struct DW_pp_controller_2020a_T {
  nav_slalgs_internal_PurePursu_T obj; // '<Root>/Pure Pursuit Controller'
  ros_slroscpp_internal_block_P_T obj_l;// '<S9>/SinkBlock'
  ros_slroscpp_internal_block_S_T obj_m;// '<S6>/SourceBlock'
  ros_slroscpp_internal_block_S_T obj_c;// '<S5>/SourceBlock'
};

// Parameters (default storage)
struct P_pp_controller_2020a_T_ {
  real_T Lpath[22];                    // Variable: Lpath
                                          //  Referenced by: '<Root>/Constant2'

  real_T d;                            // Variable: d
                                          //  Referenced by: '<S4>/Gain1'

  real_T goalLoc[2];                   // Variable: goalLoc
                                          //  Referenced by: '<Root>/Constant3'

  real_T r;                            // Variable: r
                                          //  Referenced by:
                                          //    '<S4>/Gain'
                                          //    '<S4>/Gain1'

  SL_Bus_pp_controller_2020a_nav_msgs_Odometry Out1_Y0;// Computed Parameter: Out1_Y0
                                                          //  Referenced by: '<S11>/Out1'

  SL_Bus_pp_controller_2020a_nav_msgs_Odometry Constant_Value;// Computed Parameter: Constant_Value
                                                                 //  Referenced by: '<S6>/Constant'

  SL_Bus_pp_controller_2020a_geometry_msgs_Twist Constant_Value_j;// Computed Parameter: Constant_Value_j
                                                                     //  Referenced by: '<S8>/Constant'

  SL_Bus_pp_controller_2020a_std_msgs_Bool Out1_Y0_e;// Computed Parameter: Out1_Y0_e
                                                        //  Referenced by: '<S10>/Out1'

  SL_Bus_pp_controller_2020a_std_msgs_Bool Constant_Value_d;// Computed Parameter: Constant_Value_d
                                                               //  Referenced by: '<S5>/Constant'

  real_T PurePursuitController_DesiredLi;// Expression: 0.2
                                            //  Referenced by: '<Root>/Pure Pursuit Controller'

  real_T PurePursuitController_MaxAngula;// Expression: 2
                                            //  Referenced by: '<Root>/Pure Pursuit Controller'

  real_T PurePursuitController_Lookahead;// Expression: 0.35
                                            //  Referenced by: '<Root>/Pure Pursuit Controller'

  real_T Constant1_Value;              // Expression: 0
                                          //  Referenced by: '<Root>/Constant1'

  real_T Constant_Value_b;             // Expression: 0
                                          //  Referenced by: '<Root>/Constant'

  real_T Constant_Value_o;             // Expression: 0.02
                                          //  Referenced by: '<S1>/Constant'

  real_T Gain2_Gain;                   // Expression: 60/(2*pi)
                                          //  Referenced by: '<S4>/Gain2'

  real_T Gain3_Gain;                   // Expression: 60/(2*pi)
                                          //  Referenced by: '<S4>/Gain3'

};

// Real-time Model Data Structure
struct tag_RTM_pp_controller_2020a_T {
  const char_T * volatile errorStatus;

  //
  //  Timing:
  //  The following substructure contains information regarding
  //  the timing information for the model.

  struct {
    struct {
      uint8_T TID[2];
    } TaskCounters;

    boolean_T stopRequestedFlag;
  } Timing;
};

// Block parameters (default storage)
#ifdef __cplusplus

extern "C"
{

#endif

  extern P_pp_controller_2020a_T pp_controller_2020a_P;

#ifdef __cplusplus

}

#endif

// Block signals (default storage)
#ifdef __cplusplus

extern "C"
{

#endif

  extern struct B_pp_controller_2020a_T pp_controller_2020a_B;

#ifdef __cplusplus

}

#endif

// Block states (default storage)
extern struct DW_pp_controller_2020a_T pp_controller_2020a_DW;

// External function called from main
#ifdef __cplusplus

extern "C"
{

#endif

  extern void pp_controller_2020a_SetEventsForThisBaseStep(boolean_T *eventFlags);

#ifdef __cplusplus

}

#endif

#ifdef __cplusplus

extern "C"
{

#endif

  // Model entry point functions
  extern void pp_controller_2020a_initialize(void);
  extern void pp_controller_2020a_step0(void);
  extern void pp_controller_2020a_step1(void);
  extern void pp_controller_2020a_step(int_T tid);
  extern void pp_controller_2020a_terminate(void);

#ifdef __cplusplus

}

#endif

// Real-time Model object
#ifdef __cplusplus

extern "C"
{

#endif

  extern RT_MODEL_pp_controller_2020a_T *const pp_controller_2020a_M;

#ifdef __cplusplus

}

#endif

extern volatile boolean_T stopRequested;
extern volatile boolean_T runModel;

//-
//  The generated code includes comments that allow you to trace directly
//  back to the appropriate location in the model.  The basic format
//  is <system>/block_name, where system is the system number (uniquely
//  assigned by Simulink) and block_name is the name of the block.
//
//  Use the MATLAB hilite_system command to trace the generated code back
//  to the model.  For example,
//
//  hilite_system('<S3>')    - opens system 3
//  hilite_system('<S3>/Kp') - opens and selects block Kp which resides in S3
//
//  Here is the system hierarchy for this model
//
//  '<Root>' : 'pp_controller_2020a'
//  '<S1>'   : 'pp_controller_2020a/Check Distance To Goal'
//  '<S2>'   : 'pp_controller_2020a/Command Velocity Publisher'
//  '<S3>'   : 'pp_controller_2020a/Conversion1'
//  '<S4>'   : 'pp_controller_2020a/Plant Input'
//  '<S5>'   : 'pp_controller_2020a/Subscribe1'
//  '<S6>'   : 'pp_controller_2020a/Subscribe2'
//  '<S7>'   : 'pp_controller_2020a/Zero-Velocity At Goal'
//  '<S8>'   : 'pp_controller_2020a/Command Velocity Publisher/Blank Message'
//  '<S9>'   : 'pp_controller_2020a/Command Velocity Publisher/Publish2'
//  '<S10>'  : 'pp_controller_2020a/Subscribe1/Enabled Subsystem'
//  '<S11>'  : 'pp_controller_2020a/Subscribe2/Enabled Subsystem'

#endif                                 // RTW_HEADER_pp_controller_2020a_h_

//
// File trailer for generated code.
//
// [EOF]
//
