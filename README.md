# ROS 2 Patrol Robot Project

## Prerequisites

ROS 2 Jazzy installed.

(Optional) Add to ~/.bashrc:

source /opt/ros/jazzy/setup.bash
export TURTLEBOT3_MODEL=waffle

## Run

1. Build workspace

colcon build

2. Source workspace

source install/setup.bash

3. Launch Gazebo

ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

4. Launch Navigation2

ros2 launch turtlebot3_navigation2 navigation2.launch.py \
  use_sim_time:=True \
  map:=maps/tb3_world_map.yaml

5. In RViz, click "2D Pose Estimate" and initialize the robot pose.

6. Run patrol node

ros2 run patrol_robot patrol_node

## Expected Behavior

- Robot autonomously patrols predefined waypoints.
- Obstacle avoidance handled through Nav2.
- Visited waypoints logged with timestamps.
- Robot returns to the starting position after completing the patrol.
- Retry logic handles rejected goals and transient failures.

## Logs

Patrol logs are written to:

/tmp/patrol_log.txt
