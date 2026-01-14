# ROS 2 Voice Controlled Robot 🤖🎙️

This project demonstrates a voice-controlled mobile robot implemented using ROS 2 and Python. 
The robot responds to voice commands such as forward, backward, left, right, and stop.

## Features
- Voice command recognition using Python SpeechRecognition
- Robot motion control via /cmd_vel topic
- ROS 2 node implementation using rclpy
- Real-time interaction between speech input and robot motion

## Technologies Used
- ROS 2 (rclpy)
- Python
- geometry_msgs/Twist
- SpeechRecognition
- Ubuntu Linux

## How to Run

```bash
colcon build
source install/setup.bash
ros2 run voice_control_robot voice_node
