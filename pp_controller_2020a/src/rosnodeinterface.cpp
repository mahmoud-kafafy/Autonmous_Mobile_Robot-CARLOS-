//
// File rosnodeinterface.cpp
//
// Code generated for Simulink model 'pp_controller_2020a'.
//
// Model version                  : 1.7
// Simulink Coder version         : 9.9 (R2023a) 19-Nov-2022
// C/C++ source code generated on : Fri Apr 19 12:11:01 2024
//

#ifdef _MSC_VER

#pragma warning(push)
#pragma warning(disable : 4244)
#pragma warning(disable : 4265)
#pragma warning(disable : 4458)
#pragma warning(disable : 4100)

#else

#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wpedantic"
#pragma GCC diagnostic ignored "-Wunused-local-typedefs"
#pragma GCC diagnostic ignored "-Wredundant-decls"
#pragma GCC diagnostic ignored "-Wnon-virtual-dtor"
#pragma GCC diagnostic ignored "-Wdelete-non-virtual-dtor"
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wunused-variable"
#pragma GCC diagnostic ignored "-Wshadow"

#endif                                 //_MSC_VER

#include "pp_controller_2020a.h"
#include "rosnodeinterface.h"
#include <thread>
#include <chrono>
#include <utility>

namespace ros
{
  namespace matlab
  {
    NodeInterface::NodeInterface()
      : mNode()
      , mBaseRateSem()
      , mBaseRateThread()
      , mSchedulerTimer()
      , mSubRate1Sem()
      , mSubRate1Thread()
      , mStopSem()
      , mRunModel(true)
    {
    }

    NodeInterface::~NodeInterface()
    {
      terminate();
    }

    void NodeInterface::initialize(int argc, char ** argv)
    {
      try {
        mNode = std::make_shared<ros::NodeHandle>();
        ROS_INFO("** Starting the model \"pp_controller_2020a\" **\n");

        // initialize the model which will initialize the publishers and subscribers
        rtmSetErrorStatus(pp_controller_2020a_M, (NULL));
        pp_controller_2020a_initialize();

        // create the threads for the rates in the Model
        mBaseRateThread = std::make_shared<std::thread>(&NodeInterface::
          baseRateTask, this);
        mSubRate1Thread = std::make_shared<std::thread>(&NodeInterface::
          subRate1Task, this);

        // create scheduler timer to run the scheduler callback
        mSchedulerTimer = std::make_shared<ros::WallTimer>
          (mNode->createWallTimer(ros::WallDuration(50000000*1e-9),
            boost::bind(&NodeInterface::schedulerCallback, this, _1)));
        mSchedulerTimer->start();
      } catch (std::exception& ex) {
        std::cout << ex.what() << std::endl;
        throw ex;
      }
    }

    int NodeInterface::run()
    {
      ros::spin();
      mRunModel = false;
      return 0;
    }

    boolean_T NodeInterface::getStopRequestedFlag(void)
    {

#ifndef rtmGetStopRequested

      return (!(rtmGetErrorStatus(pp_controller_2020a_M)
                == (NULL)));

#else

      return (!(rtmGetErrorStatus(pp_controller_2020a_M)
                == (NULL)) || rtmGetStopRequested(pp_controller_2020a_M));

#endif

    }

    void NodeInterface::terminate(void)
    {
      if (mBaseRateThread.get()) {
        mBaseRateSem.notify();
        mBaseRateThread->join();
        mSubRate1Sem.notify();
        mSubRate1Thread->join();
        mSubRate1Thread.reset();
        mRunModel = false;
        mBaseRateThread.reset();
        if (mSchedulerTimer.get()) {
          mSchedulerTimer->stop();
          mSchedulerTimer.reset();
        }

        pp_controller_2020a_terminate();
        mNode.reset();
      }
    }

    //
    // Scheduler Task using ROS Wall clock timer to run base-rate
    //
    void NodeInterface::schedulerCallback(const ros::WallTimerEvent& ev)
    {
      if (mRunModel) {
        mBaseRateSem.notify();
      }
    }

    // Base-rate task for multi-tasking model
    void NodeInterface::baseRateTask(void)
    {
      mRunModel = (rtmGetErrorStatus(pp_controller_2020a_M) ==
                   (NULL));
      while (mRunModel) {
        mBaseRateSem.wait();

#ifdef MW_DEBUG_LOG

        ROS_INFO("** Base rate task semaphore received\n");

#endif

        if (!mRunModel)
          break;

        //Check if subrate 1 should be unblocked
        if (rtmStepTask(pp_controller_2020a_M, 1)) {
          mSubRate1Sem.notify();
        }

        pp_controller_2020a_step(0);
        mRunModel &= !NodeInterface::getStopRequestedFlag();//If RunModel and not stop requested
      }

      // Shutdown the ROS node
      ros::shutdown();
    }

    void NodeInterface::subRate1Task(void)
    {
      while (mRunModel) {
        mSubRate1Sem.wait();

#ifdef MW_DEBUG_LOG

        ROS_INFO("** Sub-rate 1 task semaphore received\n");

#endif

        if (!mRunModel)
          break;
        pp_controller_2020a_step(1);
      }
    }
  }                                    //namespace matlab
}                                      //namespace ros

#ifdef _MSC_VER

#pragma warning(pop)

#else

#pragma GCC diagnostic pop

#endif                                 //_MSC_VER
