#include <ros.h>
#include <std_msgs/Int16.h>

ros::NodeHandle nh;

std_msgs::Int16 right_wheel_tick_count;
ros::Publisher rightPub("right_ticks", &right_wheel_tick_count);
std_msgs::Int16 left_wheel_tick_count;
ros::Publisher leftPub("left_ticks", &left_wheel_tick_count);
 
#define encoder_L    2
#define encoder_R    3

unsigned int left_ticks=0;
unsigned int right_ticks=0;


void setup() {
nh.getHardware()->setBaud(115200);
nh.initNode();
nh.advertise(rightPub);
nh.advertise(leftPub);
pinMode(encoder_L,INPUT); 
pinMode(encoder_R,INPUT);

attachInterrupt(digitalPinToInterrupt(2),ISR_A,CHANGE);
attachInterrupt(digitalPinToInterrupt(3),ISR_B,CHANGE);

}

void loop() {
 right_wheel_tick_count.data = right_ticks; 
 left_wheel_tick_count.data = left_ticks;// Replace with your desired floating-point value
rightPub.publish( &right_wheel_tick_count );
leftPub.publish( &left_wheel_tick_count );
nh.spinOnce();
  delay(100);

}

void ISR_A(void)
{
  left_ticks++;
  
  
}
void ISR_B(void)
{
  right_ticks++;
}
