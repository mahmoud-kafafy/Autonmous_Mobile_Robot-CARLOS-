//
// File: pp_controller_2020a.cpp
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
#include "pp_controller_2020a.h"
#include "rtwtypes.h"
#include <math.h>
#include "pp_controller_2020a_private.h"

extern "C"
{

#include "rt_nonfinite.h"

}

#include <string.h>
#include "pp_controller_2020a_types.h"
#include "rt_defines.h"

// Block signals (default storage)
B_pp_controller_2020a_T pp_controller_2020a_B;

// Block states (default storage)
DW_pp_controller_2020a_T pp_controller_2020a_DW;

// Real-time model
RT_MODEL_pp_controller_2020a_T pp_controller_2020a_M_ =
  RT_MODEL_pp_controller_2020a_T();
RT_MODEL_pp_controller_2020a_T *const pp_controller_2020a_M =
  &pp_controller_2020a_M_;

// Forward declaration for local functions
static void pp_controller_2020_expand_atan2(const real_T a_data[], const int32_T
  *a_size, const real_T b_data[], const int32_T *b_size, real_T c_data[],
  int32_T *c_size);
static void pp_controller__binary_expand_op(real_T in1[3], const int32_T
  in2_data[], const real_T in3_data[], const int32_T *in3_size, const real_T
  in4_data[], const int32_T *in4_size);
static real_T pp_controller_2020a_norm(const real_T x[2]);
static void pp_controlle_closestPointOnLine(const real_T pt1[2], const real_T
  pt2[2], const real_T refPt[2], real_T closestPoint[2], real_T *distance);
static void rate_monotonic_scheduler(void);

//
// Set which subrates need to run this base step (base rate always runs).
// This function must be called prior to calling the model step function
// in order to remember which rates need to run this base step.  The
// buffering of events allows for overlapping preemption.
//
void pp_controller_2020a_SetEventsForThisBaseStep(boolean_T *eventFlags)
{
  // Task runs when its counter is zero, computed via rtmStepTask macro
  eventFlags[1] = ((boolean_T)rtmStepTask(pp_controller_2020a_M, 1));
}

//
//         This function updates active task flag for each subrate
//         and rate transition flags for tasks that exchange data.
//         The function assumes rate-monotonic multitasking scheduler.
//         The function must be called at model base rate so that
//         the generated code self-manages all its subrates and rate
//         transition flags.
//
static void rate_monotonic_scheduler(void)
{
  // Compute which subrates run during the next base time step.  Subrates
  //  are an integer multiple of the base rate counter.  Therefore, the subtask
  //  counter is reset when it reaches its limit (zero means run).

  (pp_controller_2020a_M->Timing.TaskCounters.TID[1])++;
  if ((pp_controller_2020a_M->Timing.TaskCounters.TID[1]) > 1) {// Sample time: [0.1s, 0.0s] 
    pp_controller_2020a_M->Timing.TaskCounters.TID[1] = 0;
  }
}

real_T rt_atan2d_snf(real_T u0, real_T u1)
{
  real_T y;
  if (rtIsNaN(u0) || rtIsNaN(u1)) {
    y = (rtNaN);
  } else if (rtIsInf(u0) && rtIsInf(u1)) {
    int32_T tmp;
    int32_T tmp_0;
    if (u0 > 0.0) {
      tmp = 1;
    } else {
      tmp = -1;
    }

    if (u1 > 0.0) {
      tmp_0 = 1;
    } else {
      tmp_0 = -1;
    }

    y = atan2(static_cast<real_T>(tmp), static_cast<real_T>(tmp_0));
  } else if (u1 == 0.0) {
    if (u0 > 0.0) {
      y = RT_PI / 2.0;
    } else if (u0 < 0.0) {
      y = -(RT_PI / 2.0);
    } else {
      y = 0.0;
    }
  } else {
    y = atan2(u0, u1);
  }

  return y;
}

// Function for MATLAB Function: '<Root>/Conversion1'
static void pp_controller_2020_expand_atan2(const real_T a_data[], const int32_T
  *a_size, const real_T b_data[], const int32_T *b_size, real_T c_data[],
  int32_T *c_size)
{
  int8_T csz_idx_0;
  if (*b_size == 1) {
    csz_idx_0 = static_cast<int8_T>(*a_size);
  } else {
    csz_idx_0 = 0;
  }

  *c_size = csz_idx_0;
  if (csz_idx_0 != 0) {
    *c_size = 1;
    c_data[0] = rt_atan2d_snf(a_data[0], b_data[0]);
  }
}

static void pp_controller__binary_expand_op(real_T in1[3], const int32_T
  in2_data[], const real_T in3_data[], const int32_T *in3_size, const real_T
  in4_data[], const int32_T *in4_size)
{
  int32_T loop_ub;

  // MATLAB Function: '<Root>/Conversion1'
  loop_ub = *in4_size == 1 ? *in3_size : *in4_size;
  for (int32_T i = 0; i < loop_ub; i++) {
    in1[in2_data[0]] = -in3_data[0] * 2.0 * in4_data[0];
  }

  // End of MATLAB Function: '<Root>/Conversion1'
}

static real_T pp_controller_2020a_norm(const real_T x[2])
{
  real_T t;
  real_T y;
  pp_controller_2020a_B.scale = 3.3121686421112381E-170;
  pp_controller_2020a_B.absxk = fabs(x[0]);
  if (pp_controller_2020a_B.absxk > 3.3121686421112381E-170) {
    y = 1.0;
    pp_controller_2020a_B.scale = pp_controller_2020a_B.absxk;
  } else {
    t = pp_controller_2020a_B.absxk / 3.3121686421112381E-170;
    y = t * t;
  }

  pp_controller_2020a_B.absxk = fabs(x[1]);
  if (pp_controller_2020a_B.absxk > pp_controller_2020a_B.scale) {
    t = pp_controller_2020a_B.scale / pp_controller_2020a_B.absxk;
    y = y * t * t + 1.0;
    pp_controller_2020a_B.scale = pp_controller_2020a_B.absxk;
  } else {
    t = pp_controller_2020a_B.absxk / pp_controller_2020a_B.scale;
    y += t * t;
  }

  return pp_controller_2020a_B.scale * sqrt(y);
}

static void pp_controlle_closestPointOnLine(const real_T pt1[2], const real_T
  pt2[2], const real_T refPt[2], real_T closestPoint[2], real_T *distance)
{
  int32_T b_k;
  boolean_T exitg1;
  boolean_T p;
  boolean_T p_0;
  p = false;
  p_0 = true;
  b_k = 0;
  exitg1 = false;
  while ((!exitg1) && (b_k < 2)) {
    if (!(pt1[b_k] == pt2[b_k])) {
      p_0 = false;
      exitg1 = true;
    } else {
      b_k++;
    }
  }

  if (p_0) {
    p = true;
  }

  if (p) {
    closestPoint[0] = pt1[0];
    pp_controller_2020a_B.refPt[0] = refPt[0] - pt1[0];
    closestPoint[1] = pt1[1];
    pp_controller_2020a_B.refPt[1] = refPt[1] - pt1[1];
    *distance = pp_controller_2020a_norm(pp_controller_2020a_B.refPt);
  } else {
    pp_controller_2020a_B.alpha = pt2[0] - pt1[0];
    pp_controller_2020a_B.v12 = (pt2[0] - refPt[0]) *
      pp_controller_2020a_B.alpha;
    pp_controller_2020a_B.v12_p = pp_controller_2020a_B.alpha *
      pp_controller_2020a_B.alpha;
    pp_controller_2020a_B.alpha = pt2[1] - pt1[1];
    pp_controller_2020a_B.alpha = ((pt2[1] - refPt[1]) *
      pp_controller_2020a_B.alpha + pp_controller_2020a_B.v12) /
      (pp_controller_2020a_B.alpha * pp_controller_2020a_B.alpha +
       pp_controller_2020a_B.v12_p);
    p = (pp_controller_2020a_B.alpha > 1.0);
    p_0 = (pp_controller_2020a_B.alpha < 0.0);
    if (p) {
      pp_controller_2020a_B.v12 = pt1[0];
    } else if (p_0) {
      pp_controller_2020a_B.v12 = pt2[0];
    } else {
      pp_controller_2020a_B.v12 = (1.0 - pp_controller_2020a_B.alpha) * pt2[0] +
        pp_controller_2020a_B.alpha * pt1[0];
    }

    closestPoint[0] = pp_controller_2020a_B.v12;
    pp_controller_2020a_B.refPt[0] = refPt[0] - pp_controller_2020a_B.v12;
    if (p) {
      pp_controller_2020a_B.v12 = pt1[1];
    } else if (p_0) {
      pp_controller_2020a_B.v12 = pt2[1];
    } else {
      pp_controller_2020a_B.v12 = (1.0 - pp_controller_2020a_B.alpha) * pt2[1] +
        pp_controller_2020a_B.alpha * pt1[1];
    }

    closestPoint[1] = pp_controller_2020a_B.v12;
    pp_controller_2020a_B.refPt[1] = refPt[1] - pp_controller_2020a_B.v12;
    *distance = pp_controller_2020a_norm(pp_controller_2020a_B.refPt);
  }
}

// Model step function for TID0
void pp_controller_2020a_step0(void)   // Sample time: [0.05s, 0.0s]
{
  {                                    // Sample time: [0.05s, 0.0s]
    rate_monotonic_scheduler();
  }
}

// Model step function for TID1
void pp_controller_2020a_step1(void)   // Sample time: [0.1s, 0.0s]
{
  SL_Bus_pp_controller_2020a_std_msgs_Bool b_varargout_2;
  int32_T f_size_idx_0;
  int32_T g_size_idx_0;
  int32_T i;
  int32_T tmp_data;
  int32_T trueCount;
  boolean_T b_varargout_1;
  boolean_T exitg1;
  boolean_T p;
  boolean_T rtb_LessThan;
  boolean_T searchFlag;

  // Outputs for Atomic SubSystem: '<Root>/Subscribe2'
  // MATLABSystem: '<S6>/SourceBlock'
  b_varargout_1 = Sub_pp_controller_2020a_285.getLatestMessage
    (&pp_controller_2020a_B.b_varargout_2);

  // Outputs for Enabled SubSystem: '<S6>/Enabled Subsystem' incorporates:
  //   EnablePort: '<S11>/Enable'

  if (b_varargout_1) {
    // SignalConversion generated from: '<S11>/In1'
    pp_controller_2020a_B.In1 = pp_controller_2020a_B.b_varargout_2;
  }

  // End of Outputs for SubSystem: '<S6>/Enabled Subsystem'
  // End of Outputs for SubSystem: '<Root>/Subscribe2'

  // MATLAB Function: '<Root>/Conversion1'
  pp_controller_2020a_B.lookaheadIdx = 1.0 / sqrt
    (((pp_controller_2020a_B.In1.Pose.Pose.Orientation.W *
       pp_controller_2020a_B.In1.Pose.Pose.Orientation.W +
       pp_controller_2020a_B.In1.Pose.Pose.Orientation.X *
       pp_controller_2020a_B.In1.Pose.Pose.Orientation.X) +
      pp_controller_2020a_B.In1.Pose.Pose.Orientation.Y *
      pp_controller_2020a_B.In1.Pose.Pose.Orientation.Y) +
     pp_controller_2020a_B.In1.Pose.Pose.Orientation.Z *
     pp_controller_2020a_B.In1.Pose.Pose.Orientation.Z);
  pp_controller_2020a_B.dist = pp_controller_2020a_B.In1.Pose.Pose.Orientation.W
    * pp_controller_2020a_B.lookaheadIdx;
  pp_controller_2020a_B.lookaheadEndPt_idx_0 =
    pp_controller_2020a_B.In1.Pose.Pose.Orientation.X *
    pp_controller_2020a_B.lookaheadIdx;
  pp_controller_2020a_B.minDistance =
    pp_controller_2020a_B.In1.Pose.Pose.Orientation.Y *
    pp_controller_2020a_B.lookaheadIdx;
  pp_controller_2020a_B.lookaheadIdx *=
    pp_controller_2020a_B.In1.Pose.Pose.Orientation.Z;
  pp_controller_2020a_B.aSinInput = (pp_controller_2020a_B.lookaheadEndPt_idx_0 *
    pp_controller_2020a_B.lookaheadIdx - pp_controller_2020a_B.dist *
    pp_controller_2020a_B.minDistance) * -2.0;
  pp_controller_2020a_B.b_idx_0 = pp_controller_2020a_B.aSinInput;
  if (pp_controller_2020a_B.aSinInput >= 0.99999999999999778) {
    pp_controller_2020a_B.b_idx_0 = 1.0;
  }

  if (pp_controller_2020a_B.aSinInput <= -0.99999999999999778) {
    pp_controller_2020a_B.b_idx_0 = -1.0;
  }

  pp_controller_2020a_B.eul_tmp = pp_controller_2020a_B.dist *
    pp_controller_2020a_B.dist;
  pp_controller_2020a_B.eul_tmp_k = pp_controller_2020a_B.lookaheadEndPt_idx_0 *
    pp_controller_2020a_B.lookaheadEndPt_idx_0;
  pp_controller_2020a_B.eul_tmp_c = pp_controller_2020a_B.minDistance *
    pp_controller_2020a_B.minDistance;
  pp_controller_2020a_B.eul_tmp_b = pp_controller_2020a_B.lookaheadIdx *
    pp_controller_2020a_B.lookaheadIdx;
  pp_controller_2020a_B.eul[0] = rt_atan2d_snf
    ((pp_controller_2020a_B.lookaheadEndPt_idx_0 *
      pp_controller_2020a_B.minDistance + pp_controller_2020a_B.dist *
      pp_controller_2020a_B.lookaheadIdx) * 2.0, ((pp_controller_2020a_B.eul_tmp
       + pp_controller_2020a_B.eul_tmp_k) - pp_controller_2020a_B.eul_tmp_c) -
     pp_controller_2020a_B.eul_tmp_b);
  pp_controller_2020a_B.eul[1] = asin(pp_controller_2020a_B.b_idx_0);
  pp_controller_2020a_B.eul[2] = rt_atan2d_snf
    ((pp_controller_2020a_B.minDistance * pp_controller_2020a_B.lookaheadIdx +
      pp_controller_2020a_B.dist * pp_controller_2020a_B.lookaheadEndPt_idx_0) *
     2.0, ((pp_controller_2020a_B.eul_tmp - pp_controller_2020a_B.eul_tmp_k) -
           pp_controller_2020a_B.eul_tmp_c) + pp_controller_2020a_B.eul_tmp_b);
  trueCount = 0;

  // MATLAB Function: '<Root>/Conversion1'
  searchFlag = ((pp_controller_2020a_B.aSinInput >= 0.99999999999999778) ||
                (pp_controller_2020a_B.aSinInput <= -0.99999999999999778));
  if (searchFlag) {
    for (i = 0; i < 1; i++) {
      trueCount++;
    }
  }

  f_size_idx_0 = trueCount;
  trueCount = 0;
  if (searchFlag) {
    for (i = 0; i < 1; i++) {
      trueCount++;
    }
  }

  g_size_idx_0 = trueCount;
  trueCount = 0;
  if (searchFlag) {
    for (i = 0; i < 1; i++) {
      trueCount++;
    }
  }

  i = trueCount;

  // MATLAB Function: '<Root>/Conversion1'
  if (f_size_idx_0 - 1 >= 0) {
    pp_controller_2020a_B.x_data = pp_controller_2020a_B.b_idx_0;
  }

  for (trueCount = 0; trueCount < f_size_idx_0; trueCount++) {
    if (rtIsNaN(pp_controller_2020a_B.x_data)) {
      pp_controller_2020a_B.x_data = (rtNaN);
    } else if (pp_controller_2020a_B.x_data < 0.0) {
      pp_controller_2020a_B.x_data = -1.0;
    } else {
      pp_controller_2020a_B.x_data = (pp_controller_2020a_B.x_data > 0.0);
    }
  }

  if (g_size_idx_0 == i) {
    trueCount = g_size_idx_0;
    if (g_size_idx_0 - 1 >= 0) {
      pp_controller_2020a_B.i_data = rt_atan2d_snf
        (pp_controller_2020a_B.lookaheadEndPt_idx_0, pp_controller_2020a_B.dist);
    }
  } else {
    if (g_size_idx_0 - 1 >= 0) {
      pp_controller_2020a_B.y_data = pp_controller_2020a_B.lookaheadEndPt_idx_0;
    }

    if (i - 1 >= 0) {
      pp_controller_2020a_B.y_data_c = pp_controller_2020a_B.dist;
    }

    pp_controller_2020_expand_atan2(&pp_controller_2020a_B.y_data, &g_size_idx_0,
      &pp_controller_2020a_B.y_data_c, &i, &pp_controller_2020a_B.i_data,
      &trueCount);
  }

  if (searchFlag) {
    for (i = 0; i < 1; i++) {
      // MATLAB Function: '<Root>/Conversion1'
      tmp_data = 0;
    }
  }

  if (f_size_idx_0 == trueCount) {
    // MATLAB Function: '<Root>/Conversion1'
    if (f_size_idx_0 - 1 >= 0) {
      pp_controller_2020a_B.eul[0] = -pp_controller_2020a_B.x_data * 2.0 *
        pp_controller_2020a_B.i_data;
    }
  } else {
    // MATLAB Function: '<Root>/Conversion1'
    pp_controller__binary_expand_op(pp_controller_2020a_B.eul, &tmp_data,
      &pp_controller_2020a_B.x_data, &f_size_idx_0,
      &pp_controller_2020a_B.i_data, &trueCount);
  }

  // SignalConversion generated from: '<Root>/Pure Pursuit Controller' incorporates:
  //   MATLAB Function: '<Root>/Conversion1'

  pp_controller_2020a_B.TmpSignalConversionAtPurePu[0] =
    pp_controller_2020a_B.In1.Pose.Pose.Position.X;
  pp_controller_2020a_B.TmpSignalConversionAtPurePu[1] =
    pp_controller_2020a_B.In1.Pose.Pose.Position.Y;
  pp_controller_2020a_B.TmpSignalConversionAtPurePu[2] =
    pp_controller_2020a_B.eul[0];

  // Sum: '<S1>/Subtract' incorporates:
  //   Constant: '<Root>/Constant3'
  //   SignalConversion generated from: '<Root>/Pure Pursuit Controller'

  pp_controller_2020a_B.Subtract[0] =
    pp_controller_2020a_B.In1.Pose.Pose.Position.X -
    pp_controller_2020a_P.goalLoc[0];
  pp_controller_2020a_B.Subtract[1] =
    pp_controller_2020a_B.In1.Pose.Pose.Position.Y -
    pp_controller_2020a_P.goalLoc[1];

  // RelationalOperator: '<S1>/Less Than' incorporates:
  //   Constant: '<S1>/Constant'
  //   DotProduct: '<S1>/Dot Product'
  //   Sqrt: '<S1>/Sqrt'

  rtb_LessThan = (sqrt(pp_controller_2020a_B.Subtract[0] *
                       pp_controller_2020a_B.Subtract[0] +
                       pp_controller_2020a_B.Subtract[1] *
                       pp_controller_2020a_B.Subtract[1]) >
                  pp_controller_2020a_P.Constant_Value_o);

  // MATLABSystem: '<Root>/Pure Pursuit Controller' incorporates:
  //   Constant: '<Root>/Constant2'

  if (pp_controller_2020a_DW.obj.DesiredLinearVelocity !=
      pp_controller_2020a_P.PurePursuitController_DesiredLi) {
    pp_controller_2020a_DW.obj.DesiredLinearVelocity =
      pp_controller_2020a_P.PurePursuitController_DesiredLi;
  }

  if (pp_controller_2020a_DW.obj.MaxAngularVelocity !=
      pp_controller_2020a_P.PurePursuitController_MaxAngula) {
    pp_controller_2020a_DW.obj.MaxAngularVelocity =
      pp_controller_2020a_P.PurePursuitController_MaxAngula;
  }

  if (pp_controller_2020a_DW.obj.LookaheadDistance !=
      pp_controller_2020a_P.PurePursuitController_Lookahead) {
    pp_controller_2020a_DW.obj.LookaheadDistance =
      pp_controller_2020a_P.PurePursuitController_Lookahead;
  }

  searchFlag = false;
  p = true;
  trueCount = 0;
  exitg1 = false;
  while ((!exitg1) && (trueCount < 22)) {
    if ((pp_controller_2020a_DW.obj.WaypointsInternal[trueCount] ==
         pp_controller_2020a_P.Lpath[trueCount]) || (rtIsNaN
         (pp_controller_2020a_DW.obj.WaypointsInternal[trueCount]) && rtIsNaN
         (pp_controller_2020a_P.Lpath[trueCount]))) {
      trueCount++;
    } else {
      p = false;
      exitg1 = true;
    }
  }

  if (p) {
    searchFlag = true;
  }

  if (!searchFlag) {
    memcpy(&pp_controller_2020a_DW.obj.WaypointsInternal[0],
           &pp_controller_2020a_P.Lpath[0], 22U * sizeof(real_T));
    pp_controller_2020a_DW.obj.ProjectionLineIndex = 0.0;
  }

  for (i = 0; i < 22; i++) {
    pp_controller_2020a_B.b[i] = !rtIsNaN(pp_controller_2020a_P.Lpath[i]);
  }

  trueCount = 0;

  // MATLABSystem: '<Root>/Pure Pursuit Controller'
  for (i = 0; i < 11; i++) {
    searchFlag = (pp_controller_2020a_B.b[i] && pp_controller_2020a_B.b[i + 11]);
    pp_controller_2020a_B.bv[i] = searchFlag;
    if (searchFlag) {
      trueCount++;
    }
  }

  f_size_idx_0 = trueCount;
  trueCount = 0;
  for (i = 0; i < 11; i++) {
    // MATLABSystem: '<Root>/Pure Pursuit Controller'
    if (pp_controller_2020a_B.bv[i]) {
      pp_controller_2020a_B.tmp_data[trueCount] = static_cast<int8_T>(i);
      trueCount++;
    }
  }

  // MATLABSystem: '<Root>/Pure Pursuit Controller' incorporates:
  //   Constant: '<Root>/Constant2'
  //   MATLAB Function: '<Root>/Conversion1'
  //   SignalConversion generated from: '<Root>/Pure Pursuit Controller'

  if (f_size_idx_0 == 0) {
    pp_controller_2020a_B.lookaheadEndPt_idx_0 = 0.0;
    pp_controller_2020a_B.dist = 0.0;
  } else {
    searchFlag = false;
    if (pp_controller_2020a_DW.obj.ProjectionLineIndex == 0.0) {
      searchFlag = true;
      pp_controller_2020a_DW.obj.ProjectionPoint[0] =
        pp_controller_2020a_P.Lpath[pp_controller_2020a_B.tmp_data[0]];
      pp_controller_2020a_DW.obj.ProjectionPoint[1] =
        pp_controller_2020a_P.Lpath[pp_controller_2020a_B.tmp_data[0] + 11];
      pp_controller_2020a_DW.obj.ProjectionLineIndex = 1.0;
    }

    if (f_size_idx_0 == 1) {
      pp_controller_2020a_B.lookaheadEndPt_idx_0 =
        pp_controller_2020a_P.Lpath[pp_controller_2020a_B.tmp_data[0]];
      pp_controller_2020a_DW.obj.ProjectionPoint[0] =
        pp_controller_2020a_B.lookaheadEndPt_idx_0;
      pp_controller_2020a_DW.obj.LookaheadPoint[0] =
        pp_controller_2020a_B.lookaheadEndPt_idx_0;
      pp_controller_2020a_B.lookaheadEndPt_idx_0 =
        pp_controller_2020a_P.Lpath[pp_controller_2020a_B.tmp_data[0] + 11];
      pp_controller_2020a_DW.obj.ProjectionPoint[1] =
        pp_controller_2020a_B.lookaheadEndPt_idx_0;
      pp_controller_2020a_DW.obj.LookaheadPoint[1] =
        pp_controller_2020a_B.lookaheadEndPt_idx_0;
    } else {
      i = pp_controller_2020a_B.tmp_data[static_cast<int32_T>
        (pp_controller_2020a_DW.obj.ProjectionLineIndex + 1.0) - 1];
      pp_controller_2020a_B.rtb_Subtract_m[0] = pp_controller_2020a_P.Lpath[i];
      pp_controller_2020a_B.rtb_Subtract_m[1] = pp_controller_2020a_P.Lpath[i +
        11];
      for (g_size_idx_0 = 0; g_size_idx_0 < 2; g_size_idx_0++) {
        pp_controller_2020a_B.dv1[g_size_idx_0] =
          pp_controller_2020a_DW.obj.ProjectionPoint[g_size_idx_0];
      }

      pp_controlle_closestPointOnLine(pp_controller_2020a_B.dv1,
        pp_controller_2020a_B.rtb_Subtract_m,
        &pp_controller_2020a_B.TmpSignalConversionAtPurePu[0],
        pp_controller_2020a_DW.obj.ProjectionPoint,
        &pp_controller_2020a_B.minDistance);
      i = pp_controller_2020a_B.tmp_data[static_cast<int32_T>
        (pp_controller_2020a_DW.obj.ProjectionLineIndex + 1.0) - 1];
      pp_controller_2020a_B.rtb_Subtract_m[0] =
        pp_controller_2020a_DW.obj.ProjectionPoint[0] -
        pp_controller_2020a_P.Lpath[i];
      pp_controller_2020a_B.rtb_Subtract_m[1] =
        pp_controller_2020a_DW.obj.ProjectionPoint[1] -
        pp_controller_2020a_P.Lpath[i + 11];
      pp_controller_2020a_B.dist = pp_controller_2020a_norm
        (pp_controller_2020a_B.rtb_Subtract_m);
      pp_controller_2020a_B.lookaheadIdx =
        pp_controller_2020a_DW.obj.ProjectionLineIndex + 1.0;
      trueCount = static_cast<int32_T>((1.0 -
        (pp_controller_2020a_DW.obj.ProjectionLineIndex + 1.0)) +
        (static_cast<real_T>(f_size_idx_0) - 1.0)) - 1;
      tmp_data = 0;
      exitg1 = false;
      while ((!exitg1) && (tmp_data <= trueCount)) {
        pp_controller_2020a_B.aSinInput = pp_controller_2020a_B.lookaheadIdx +
          static_cast<real_T>(tmp_data);
        if ((!searchFlag) && (pp_controller_2020a_B.dist >
                              pp_controller_2020a_DW.obj.LookaheadDistance)) {
          exitg1 = true;
        } else {
          i = pp_controller_2020a_B.tmp_data[static_cast<int32_T>
            (pp_controller_2020a_B.aSinInput) - 1];
          pp_controller_2020a_B.lookaheadEndPt_idx_0 =
            pp_controller_2020a_P.Lpath[i];
          g_size_idx_0 = pp_controller_2020a_B.tmp_data[static_cast<int32_T>
            (pp_controller_2020a_B.aSinInput + 1.0) - 1];
          pp_controller_2020a_B.eul_tmp =
            pp_controller_2020a_P.Lpath[g_size_idx_0];
          pp_controller_2020a_B.rtb_Subtract_m[0] =
            pp_controller_2020a_B.lookaheadEndPt_idx_0 -
            pp_controller_2020a_B.eul_tmp;
          pp_controller_2020a_B.dv1[0] =
            pp_controller_2020a_B.lookaheadEndPt_idx_0;
          pp_controller_2020a_B.dv[0] = pp_controller_2020a_B.eul_tmp;
          pp_controller_2020a_B.lookaheadEndPt_idx_0 =
            pp_controller_2020a_P.Lpath[i + 11];
          pp_controller_2020a_B.eul_tmp =
            pp_controller_2020a_P.Lpath[g_size_idx_0 + 11];
          pp_controller_2020a_B.rtb_Subtract_m[1] =
            pp_controller_2020a_B.lookaheadEndPt_idx_0 -
            pp_controller_2020a_B.eul_tmp;
          pp_controller_2020a_B.dv1[1] =
            pp_controller_2020a_B.lookaheadEndPt_idx_0;
          pp_controller_2020a_B.dv[1] = pp_controller_2020a_B.eul_tmp;
          pp_controller_2020a_B.dist += pp_controller_2020a_norm
            (pp_controller_2020a_B.rtb_Subtract_m);
          pp_controlle_closestPointOnLine(pp_controller_2020a_B.dv1,
            pp_controller_2020a_B.dv,
            &pp_controller_2020a_B.TmpSignalConversionAtPurePu[0],
            pp_controller_2020a_B.Subtract,
            &pp_controller_2020a_B.lookaheadEndPt_idx_0);
          if (pp_controller_2020a_B.lookaheadEndPt_idx_0 <
              pp_controller_2020a_B.minDistance) {
            pp_controller_2020a_B.minDistance =
              pp_controller_2020a_B.lookaheadEndPt_idx_0;
            pp_controller_2020a_DW.obj.ProjectionPoint[0] =
              pp_controller_2020a_B.Subtract[0];
            pp_controller_2020a_DW.obj.ProjectionPoint[1] =
              pp_controller_2020a_B.Subtract[1];
            pp_controller_2020a_DW.obj.ProjectionLineIndex =
              pp_controller_2020a_B.aSinInput;
          }

          tmp_data++;
        }
      }

      i = pp_controller_2020a_B.tmp_data[static_cast<int32_T>
        (pp_controller_2020a_DW.obj.ProjectionLineIndex + 1.0) - 1];
      pp_controller_2020a_B.lookaheadEndPt_idx_0 = pp_controller_2020a_P.Lpath[i];
      pp_controller_2020a_B.rtb_Subtract_m[0] =
        pp_controller_2020a_DW.obj.ProjectionPoint[0] -
        pp_controller_2020a_B.lookaheadEndPt_idx_0;
      pp_controller_2020a_B.Subtract[0] =
        pp_controller_2020a_DW.obj.ProjectionPoint[0];
      pp_controller_2020a_B.minDistance = pp_controller_2020a_P.Lpath[i + 11];
      pp_controller_2020a_B.rtb_Subtract_m[1] =
        pp_controller_2020a_DW.obj.ProjectionPoint[1] -
        pp_controller_2020a_B.minDistance;
      pp_controller_2020a_B.Subtract[1] =
        pp_controller_2020a_DW.obj.ProjectionPoint[1];
      pp_controller_2020a_B.dist = pp_controller_2020a_norm
        (pp_controller_2020a_B.rtb_Subtract_m);
      pp_controller_2020a_B.aSinInput = pp_controller_2020a_B.dist -
        pp_controller_2020a_DW.obj.LookaheadDistance;
      pp_controller_2020a_B.lookaheadIdx =
        pp_controller_2020a_DW.obj.ProjectionLineIndex;
      while ((pp_controller_2020a_B.aSinInput < 0.0) &&
             (pp_controller_2020a_B.lookaheadIdx < static_cast<real_T>
              (f_size_idx_0) - 1.0)) {
        pp_controller_2020a_B.lookaheadIdx++;
        i = pp_controller_2020a_B.tmp_data[static_cast<int32_T>
          (pp_controller_2020a_B.lookaheadIdx) - 1];
        pp_controller_2020a_B.aSinInput = pp_controller_2020a_P.Lpath[i];
        pp_controller_2020a_B.Subtract[0] = pp_controller_2020a_B.aSinInput;
        trueCount = pp_controller_2020a_B.tmp_data[static_cast<int32_T>
          (pp_controller_2020a_B.lookaheadIdx + 1.0) - 1];
        pp_controller_2020a_B.minDistance =
          pp_controller_2020a_P.Lpath[trueCount];
        pp_controller_2020a_B.lookaheadEndPt_idx_0 =
          pp_controller_2020a_B.minDistance;
        pp_controller_2020a_B.rtb_Subtract_m[0] =
          pp_controller_2020a_B.aSinInput - pp_controller_2020a_B.minDistance;
        pp_controller_2020a_B.aSinInput = pp_controller_2020a_P.Lpath[i + 11];
        pp_controller_2020a_B.Subtract[1] = pp_controller_2020a_B.aSinInput;
        pp_controller_2020a_B.minDistance =
          pp_controller_2020a_P.Lpath[trueCount + 11];
        pp_controller_2020a_B.rtb_Subtract_m[1] =
          pp_controller_2020a_B.aSinInput - pp_controller_2020a_B.minDistance;
        pp_controller_2020a_B.dist += pp_controller_2020a_norm
          (pp_controller_2020a_B.rtb_Subtract_m);
        pp_controller_2020a_B.aSinInput = pp_controller_2020a_B.dist -
          pp_controller_2020a_DW.obj.LookaheadDistance;
      }

      pp_controller_2020a_B.rtb_Subtract_m[0] = pp_controller_2020a_B.Subtract[0]
        - pp_controller_2020a_B.lookaheadEndPt_idx_0;
      pp_controller_2020a_B.rtb_Subtract_m[1] = pp_controller_2020a_B.Subtract[1]
        - pp_controller_2020a_B.minDistance;
      pp_controller_2020a_B.dist = pp_controller_2020a_B.aSinInput /
        pp_controller_2020a_norm(pp_controller_2020a_B.rtb_Subtract_m);
      if (pp_controller_2020a_B.dist > 0.0) {
        pp_controller_2020a_DW.obj.LookaheadPoint[0] = (1.0 -
          pp_controller_2020a_B.dist) *
          pp_controller_2020a_B.lookaheadEndPt_idx_0 +
          pp_controller_2020a_B.dist * pp_controller_2020a_B.Subtract[0];
        pp_controller_2020a_DW.obj.LookaheadPoint[1] = (1.0 -
          pp_controller_2020a_B.dist) * pp_controller_2020a_B.minDistance +
          pp_controller_2020a_B.dist * pp_controller_2020a_B.Subtract[1];
      } else {
        pp_controller_2020a_DW.obj.LookaheadPoint[0] =
          pp_controller_2020a_B.lookaheadEndPt_idx_0;
        pp_controller_2020a_DW.obj.LookaheadPoint[1] =
          pp_controller_2020a_B.minDistance;
      }
    }

    pp_controller_2020a_B.lookaheadEndPt_idx_0 = rt_atan2d_snf
      (pp_controller_2020a_DW.obj.LookaheadPoint[1] -
       pp_controller_2020a_B.In1.Pose.Pose.Position.Y,
       pp_controller_2020a_DW.obj.LookaheadPoint[0] -
       pp_controller_2020a_B.In1.Pose.Pose.Position.X) -
      pp_controller_2020a_B.eul[0];
    if (fabs(pp_controller_2020a_B.lookaheadEndPt_idx_0) > 3.1415926535897931) {
      if (rtIsNaN(pp_controller_2020a_B.lookaheadEndPt_idx_0 +
                  3.1415926535897931) || rtIsInf
          (pp_controller_2020a_B.lookaheadEndPt_idx_0 + 3.1415926535897931)) {
        pp_controller_2020a_B.dist = (rtNaN);
      } else if (pp_controller_2020a_B.lookaheadEndPt_idx_0 + 3.1415926535897931
                 == 0.0) {
        pp_controller_2020a_B.dist = 0.0;
      } else {
        pp_controller_2020a_B.dist = fmod
          (pp_controller_2020a_B.lookaheadEndPt_idx_0 + 3.1415926535897931,
           6.2831853071795862);
        searchFlag = (pp_controller_2020a_B.dist == 0.0);
        if (!searchFlag) {
          pp_controller_2020a_B.minDistance = fabs
            ((pp_controller_2020a_B.lookaheadEndPt_idx_0 + 3.1415926535897931) /
             6.2831853071795862);
          searchFlag = !(fabs(pp_controller_2020a_B.minDistance - floor
                              (pp_controller_2020a_B.minDistance + 0.5)) >
                         2.2204460492503131E-16 *
                         pp_controller_2020a_B.minDistance);
        }

        if (searchFlag) {
          pp_controller_2020a_B.dist = 0.0;
        } else if (pp_controller_2020a_B.lookaheadEndPt_idx_0 +
                   3.1415926535897931 < 0.0) {
          pp_controller_2020a_B.dist += 6.2831853071795862;
        }
      }

      if ((pp_controller_2020a_B.dist == 0.0) &&
          (pp_controller_2020a_B.lookaheadEndPt_idx_0 + 3.1415926535897931 > 0.0))
      {
        pp_controller_2020a_B.dist = 6.2831853071795862;
      }

      pp_controller_2020a_B.lookaheadEndPt_idx_0 = pp_controller_2020a_B.dist -
        3.1415926535897931;
    }

    pp_controller_2020a_B.dist = 2.0 * sin
      (pp_controller_2020a_B.lookaheadEndPt_idx_0) /
      pp_controller_2020a_DW.obj.LookaheadDistance;
    if (fabs(fabs(pp_controller_2020a_B.lookaheadEndPt_idx_0) -
             3.1415926535897931) < 1.4901161193847656E-8) {
      if (rtIsNaN(pp_controller_2020a_B.dist)) {
        pp_controller_2020a_B.dist = (rtNaN);
      } else if (pp_controller_2020a_B.dist < 0.0) {
        pp_controller_2020a_B.dist = -1.0;
      } else {
        pp_controller_2020a_B.dist = (pp_controller_2020a_B.dist > 0.0);
      }
    }

    if (fabs(pp_controller_2020a_B.dist) >
        pp_controller_2020a_DW.obj.MaxAngularVelocity) {
      if (rtIsNaN(pp_controller_2020a_B.dist)) {
        pp_controller_2020a_B.lookaheadEndPt_idx_0 = (rtNaN);
      } else if (pp_controller_2020a_B.dist < 0.0) {
        pp_controller_2020a_B.lookaheadEndPt_idx_0 = -1.0;
      } else {
        pp_controller_2020a_B.lookaheadEndPt_idx_0 = (pp_controller_2020a_B.dist
          > 0.0);
      }

      pp_controller_2020a_B.dist = pp_controller_2020a_B.lookaheadEndPt_idx_0 *
        pp_controller_2020a_DW.obj.MaxAngularVelocity;
    }

    pp_controller_2020a_B.lookaheadEndPt_idx_0 =
      pp_controller_2020a_DW.obj.DesiredLinearVelocity;
    pp_controller_2020a_DW.obj.LastPose[0] =
      pp_controller_2020a_B.In1.Pose.Pose.Position.X;
    pp_controller_2020a_DW.obj.LastPose[1] =
      pp_controller_2020a_B.In1.Pose.Pose.Position.Y;
    pp_controller_2020a_DW.obj.LastPose[2] = pp_controller_2020a_B.eul[0];
  }

  // Outputs for Atomic SubSystem: '<Root>/Subscribe1'
  // MATLABSystem: '<S5>/SourceBlock'
  searchFlag = Sub_pp_controller_2020a_257.getLatestMessage(&b_varargout_2);

  // Outputs for Enabled SubSystem: '<S5>/Enabled Subsystem' incorporates:
  //   EnablePort: '<S10>/Enable'

  if (searchFlag) {
    // SignalConversion generated from: '<S10>/In1'
    pp_controller_2020a_B.In1_j = b_varargout_2;
  }

  // End of MATLABSystem: '<S5>/SourceBlock'
  // End of Outputs for SubSystem: '<S5>/Enabled Subsystem'
  // End of Outputs for SubSystem: '<Root>/Subscribe1'

  // Switch: '<Root>/Switch' incorporates:
  //   Constant: '<Root>/Constant'
  //   MATLABSystem: '<Root>/Pure Pursuit Controller'
  //   Product: '<S7>/Product'

  if (pp_controller_2020a_B.In1_j.Data) {
    pp_controller_2020a_B.lookaheadEndPt_idx_0 *= static_cast<real_T>
      (rtb_LessThan);
  } else {
    pp_controller_2020a_B.lookaheadEndPt_idx_0 =
      pp_controller_2020a_P.Constant_Value_b;
  }

  // Gain: '<S4>/Gain' incorporates:
  //   Switch: '<Root>/Switch'

  pp_controller_2020a_B.minDistance = 1.0 / pp_controller_2020a_P.r *
    pp_controller_2020a_B.lookaheadEndPt_idx_0;

  // Switch: '<Root>/Switch1' incorporates:
  //   Constant: '<Root>/Constant1'
  //   MATLABSystem: '<Root>/Pure Pursuit Controller'
  //   Product: '<S7>/Product1'

  if (pp_controller_2020a_B.In1_j.Data) {
    pp_controller_2020a_B.lookaheadEndPt_idx_0 = static_cast<real_T>
      (rtb_LessThan) * pp_controller_2020a_B.dist;
  } else {
    pp_controller_2020a_B.lookaheadEndPt_idx_0 =
      pp_controller_2020a_P.Constant1_Value;
  }

  // Gain: '<S4>/Gain1' incorporates:
  //   Switch: '<Root>/Switch1'

  pp_controller_2020a_B.dist = pp_controller_2020a_P.d / (2.0 *
    pp_controller_2020a_P.r) * pp_controller_2020a_B.lookaheadEndPt_idx_0;

  // Outputs for Enabled SubSystem: '<Root>/Command Velocity Publisher' incorporates:
  //   EnablePort: '<S2>/Enable1'

  // Outputs for Atomic SubSystem: '<Root>/Subscribe2'
  // MATLABSystem: '<S6>/SourceBlock'
  if (b_varargout_1) {
    // BusAssignment: '<S2>/Bus Assignment1' incorporates:
    //   Constant: '<S8>/Constant'
    //   Gain: '<S4>/Gain2'
    //   Gain: '<S4>/Gain3'
    //   Sum: '<S4>/Sum'
    //   Sum: '<S4>/Sum1'

    pp_controller_2020a_B.BusAssignment1 =
      pp_controller_2020a_P.Constant_Value_j;
    pp_controller_2020a_B.BusAssignment1.Linear.X =
      (pp_controller_2020a_B.minDistance + pp_controller_2020a_B.dist) *
      pp_controller_2020a_P.Gain2_Gain;
    pp_controller_2020a_B.BusAssignment1.Linear.Y =
      (pp_controller_2020a_B.minDistance - pp_controller_2020a_B.dist) *
      pp_controller_2020a_P.Gain3_Gain;

    // Outputs for Atomic SubSystem: '<S2>/Publish2'
    // MATLABSystem: '<S9>/SinkBlock'
    Pub_pp_controller_2020a_226.publish(&pp_controller_2020a_B.BusAssignment1);

    // End of Outputs for SubSystem: '<S2>/Publish2'
  }

  // End of Outputs for SubSystem: '<Root>/Subscribe2'
  // End of Outputs for SubSystem: '<Root>/Command Velocity Publisher'

  // Stop: '<Root>/Stop Simulation' incorporates:
  //   Logic: '<Root>/NOT'

  if (!rtb_LessThan) {
    rtmSetStopRequested(pp_controller_2020a_M, 1);
  }

  // End of Stop: '<Root>/Stop Simulation'
}

// Use this function only if you need to maintain compatibility with an existing static main program.
void pp_controller_2020a_step(int_T tid)
{
  switch (tid) {
   case 0 :
    pp_controller_2020a_step0();
    break;

   case 1 :
    pp_controller_2020a_step1();
    break;

   default :
    // do nothing
    break;
  }
}

// Model initialize function
void pp_controller_2020a_initialize(void)
{
  // Registration code

  // initialize non-finites
  rt_InitInfAndNaN(sizeof(real_T));

  {
    int32_T i;
    char_T b_zeroDelimTopic_0[19];
    char_T b_zeroDelimTopic[17];
    char_T b_zeroDelimTopic_1[8];
    static const char_T tmp[7] = { '/', 'w', 'h', 'e', 'e', 'l', 's' };

    static const char_T tmp_0[16] = { '/', 'd', 'e', 't', 'e', 'c', 't', 'e',
      'd', '_', 'o', 'b', 'j', 'e', 'c', 't' };

    static const char_T tmp_1[18] = { '/', 'o', 'd', 'o', 'm', 'e', 't', 'r',
      'y', '/', 'f', 'i', 'l', 't', 'e', 'r', 'e', 'd' };

    // SystemInitialize for Enabled SubSystem: '<Root>/Command Velocity Publisher' 
    // SystemInitialize for Atomic SubSystem: '<S2>/Publish2'
    // Start for MATLABSystem: '<S9>/SinkBlock'
    pp_controller_2020a_DW.obj_l.matlabCodegenIsDeleted = false;
    pp_controller_2020a_DW.obj_l.isInitialized = 1;
    for (i = 0; i < 7; i++) {
      b_zeroDelimTopic_1[i] = tmp[i];
    }

    b_zeroDelimTopic_1[7] = '\x00';
    Pub_pp_controller_2020a_226.createPublisher(&b_zeroDelimTopic_1[0], 105);
    pp_controller_2020a_DW.obj_l.isSetupComplete = true;

    // End of Start for MATLABSystem: '<S9>/SinkBlock'
    // End of SystemInitialize for SubSystem: '<S2>/Publish2'
    // End of SystemInitialize for SubSystem: '<Root>/Command Velocity Publisher' 

    // SystemInitialize for Atomic SubSystem: '<Root>/Subscribe1'
    // SystemInitialize for Enabled SubSystem: '<S5>/Enabled Subsystem'
    // SystemInitialize for SignalConversion generated from: '<S10>/In1' incorporates:
    //   Outport: '<S10>/Out1'

    pp_controller_2020a_B.In1_j = pp_controller_2020a_P.Out1_Y0_e;

    // End of SystemInitialize for SubSystem: '<S5>/Enabled Subsystem'

    // Start for MATLABSystem: '<S5>/SourceBlock'
    pp_controller_2020a_DW.obj_c.matlabCodegenIsDeleted = false;
    pp_controller_2020a_DW.obj_c.isInitialized = 1;
    for (i = 0; i < 16; i++) {
      b_zeroDelimTopic[i] = tmp_0[i];
    }

    b_zeroDelimTopic[16] = '\x00';
    Sub_pp_controller_2020a_257.createSubscriber(&b_zeroDelimTopic[0], 51);
    pp_controller_2020a_DW.obj_c.isSetupComplete = true;

    // End of Start for MATLABSystem: '<S5>/SourceBlock'
    // End of SystemInitialize for SubSystem: '<Root>/Subscribe1'

    // SystemInitialize for Atomic SubSystem: '<Root>/Subscribe2'
    // SystemInitialize for Enabled SubSystem: '<S6>/Enabled Subsystem'
    // SystemInitialize for SignalConversion generated from: '<S11>/In1' incorporates:
    //   Outport: '<S11>/Out1'

    pp_controller_2020a_B.In1 = pp_controller_2020a_P.Out1_Y0;

    // End of SystemInitialize for SubSystem: '<S6>/Enabled Subsystem'

    // Start for MATLABSystem: '<S6>/SourceBlock'
    pp_controller_2020a_DW.obj_m.matlabCodegenIsDeleted = false;
    pp_controller_2020a_DW.obj_m.isInitialized = 1;
    for (i = 0; i < 18; i++) {
      b_zeroDelimTopic_0[i] = tmp_1[i];
    }

    b_zeroDelimTopic_0[18] = '\x00';
    Sub_pp_controller_2020a_285.createSubscriber(&b_zeroDelimTopic_0[0], 51);
    pp_controller_2020a_DW.obj_m.isSetupComplete = true;

    // End of Start for MATLABSystem: '<S6>/SourceBlock'
    // End of SystemInitialize for SubSystem: '<Root>/Subscribe2'

    // Start for MATLABSystem: '<Root>/Pure Pursuit Controller'
    pp_controller_2020a_DW.obj.DesiredLinearVelocity =
      pp_controller_2020a_P.PurePursuitController_DesiredLi;
    pp_controller_2020a_DW.obj.MaxAngularVelocity =
      pp_controller_2020a_P.PurePursuitController_MaxAngula;
    pp_controller_2020a_DW.obj.LookaheadDistance =
      pp_controller_2020a_P.PurePursuitController_Lookahead;
    pp_controller_2020a_DW.obj.isInitialized = 1;
    for (i = 0; i < 22; i++) {
      pp_controller_2020a_DW.obj.WaypointsInternal[i] = (rtNaN);
    }

    pp_controller_2020a_DW.obj.LookaheadPoint[0] = 0.0;
    pp_controller_2020a_DW.obj.LookaheadPoint[1] = 0.0;
    pp_controller_2020a_DW.obj.LastPose[0] = 0.0;
    pp_controller_2020a_DW.obj.LastPose[1] = 0.0;
    pp_controller_2020a_DW.obj.LastPose[2] = 0.0;
    pp_controller_2020a_DW.obj.ProjectionLineIndex = 0.0;

    // End of Start for MATLABSystem: '<Root>/Pure Pursuit Controller'

    // InitializeConditions for MATLABSystem: '<Root>/Pure Pursuit Controller'
    pp_controller_2020a_DW.obj.LookaheadPoint[0] *= 0.0;
    pp_controller_2020a_DW.obj.LookaheadPoint[1] *= 0.0;
    pp_controller_2020a_DW.obj.LastPose[0] *= 0.0;
    pp_controller_2020a_DW.obj.LastPose[1] *= 0.0;
    pp_controller_2020a_DW.obj.LastPose[2] *= 0.0;
    pp_controller_2020a_DW.obj.ProjectionPoint[0] = (rtNaN);
    pp_controller_2020a_DW.obj.ProjectionPoint[1] = (rtNaN);
    pp_controller_2020a_DW.obj.ProjectionLineIndex *= 0.0;
  }
}

// Model terminate function
void pp_controller_2020a_terminate(void)
{
  // Terminate for Atomic SubSystem: '<Root>/Subscribe2'
  // Terminate for MATLABSystem: '<S6>/SourceBlock'
  if (!pp_controller_2020a_DW.obj_m.matlabCodegenIsDeleted) {
    pp_controller_2020a_DW.obj_m.matlabCodegenIsDeleted = true;
  }

  // End of Terminate for MATLABSystem: '<S6>/SourceBlock'
  // End of Terminate for SubSystem: '<Root>/Subscribe2'

  // Terminate for Atomic SubSystem: '<Root>/Subscribe1'
  // Terminate for MATLABSystem: '<S5>/SourceBlock'
  if (!pp_controller_2020a_DW.obj_c.matlabCodegenIsDeleted) {
    pp_controller_2020a_DW.obj_c.matlabCodegenIsDeleted = true;
  }

  // End of Terminate for MATLABSystem: '<S5>/SourceBlock'
  // End of Terminate for SubSystem: '<Root>/Subscribe1'

  // Terminate for Enabled SubSystem: '<Root>/Command Velocity Publisher'
  // Terminate for Atomic SubSystem: '<S2>/Publish2'
  // Terminate for MATLABSystem: '<S9>/SinkBlock'
  if (!pp_controller_2020a_DW.obj_l.matlabCodegenIsDeleted) {
    pp_controller_2020a_DW.obj_l.matlabCodegenIsDeleted = true;
  }

  // End of Terminate for MATLABSystem: '<S9>/SinkBlock'
  // End of Terminate for SubSystem: '<S2>/Publish2'
  // End of Terminate for SubSystem: '<Root>/Command Velocity Publisher'
}

//
// File trailer for generated code.
//
// [EOF]
//
