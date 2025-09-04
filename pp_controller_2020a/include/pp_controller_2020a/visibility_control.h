#ifndef PP_CONTROLLER_2020A__VISIBILITY_CONTROL_H_
#define PP_CONTROLLER_2020A__VISIBILITY_CONTROL_H_
#if defined _WIN32 || defined __CYGWIN__
  #ifdef __GNUC__
    #define PP_CONTROLLER_2020A_EXPORT __attribute__ ((dllexport))
    #define PP_CONTROLLER_2020A_IMPORT __attribute__ ((dllimport))
  #else
    #define PP_CONTROLLER_2020A_EXPORT __declspec(dllexport)
    #define PP_CONTROLLER_2020A_IMPORT __declspec(dllimport)
  #endif
  #ifdef PP_CONTROLLER_2020A_BUILDING_LIBRARY
    #define PP_CONTROLLER_2020A_PUBLIC PP_CONTROLLER_2020A_EXPORT
  #else
    #define PP_CONTROLLER_2020A_PUBLIC PP_CONTROLLER_2020A_IMPORT
  #endif
  #define PP_CONTROLLER_2020A_PUBLIC_TYPE PP_CONTROLLER_2020A_PUBLIC
  #define PP_CONTROLLER_2020A_LOCAL
#else
  #define PP_CONTROLLER_2020A_EXPORT __attribute__ ((visibility("default")))
  #define PP_CONTROLLER_2020A_IMPORT
  #if __GNUC__ >= 4
    #define PP_CONTROLLER_2020A_PUBLIC __attribute__ ((visibility("default")))
    #define PP_CONTROLLER_2020A_LOCAL  __attribute__ ((visibility("hidden")))
  #else
    #define PP_CONTROLLER_2020A_PUBLIC
    #define PP_CONTROLLER_2020A_LOCAL
  #endif
  #define PP_CONTROLLER_2020A_PUBLIC_TYPE
#endif
#endif  // PP_CONTROLLER_2020A__VISIBILITY_CONTROL_H_
// Generated 19-Apr-2024 12:11:06
// Copyright 2019-2020 The MathWorks, Inc.
