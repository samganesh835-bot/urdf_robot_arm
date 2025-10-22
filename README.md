# URDF Robot - ROS2 Project 🤖

## Overview
This ROS2 package demonstrates a **simple URDF robot** visualized in RViz2.  
The robot consists of:
- Base link (blue box)
- Two wheels (black cylinders)
- Continuous joints connecting wheels to the base

It uses `robot_state_publisher` to publish the robot state and visualize it.

---

## Features
- Simple URDF robot model
- Launch file to view in RViz2
- Fully Python/ROS2 compatible

---

## Folder Structure
urdf_robot/
├── package.xml
├── setup.py
├── resource/
│ └── urdf_robot
├── urdf/
│ └── simple_bot.urdf
├── launch/
│ └── display.launch.py
└── urdf_robot/
└── init.py


---

## How to Build and Run

1. Navigate to your workspace:
```bash
cd ~/ros2_ws


Build the package:

colcon build --packages-select urdf_robot


Source the workspace:

source install/setup.bash


Launch the robot in RViz2:

ros2 launch urdf_robot display.launch.py
