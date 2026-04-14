# ROS 2 Patrol Robot Project

## Steps to run

1. Build workspace:
colcon build

2. Source workspace:
source install/setup.bash

3. Set TURTLEBOT3_MODEL=waffle

4. Launch simulation:
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py

5. Launch navigation:
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=maps/tb3_world_map.yaml

6. Run patrol node:
ros2 run patrol_robot patrol_node

Output:
The robot autonomously patrols predefined waypoints, avoids obstacles, logs visited waypoints with timestamps, and returns to the starting position.
Logs are stored in /tmp/patrol_log.txt (used result_callback())

Also implemented retry logic for robustness.
