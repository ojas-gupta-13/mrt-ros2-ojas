NOTE: The commit named "Completed Task 3 C3" has a typo, its actually C2.


1) rover_basics:
ros2 run rover_basics battery_publisher
ros2 run rover_basics mode_server
ros2 run rover_basics waypoint_driver (I accidentally put this in rover_basics)
 launch file: ros2 launch rover_basics bringup.launch.py
 
 2) rover_brain:
 
 ros2 run rover_brain health_node
 ros2 run rover_brain mode_server
 ros2 run rover_brain counter_pub
 ros2 run rover_brain counter_sub
 
 3) rover_description:
 rviz launch file: ros2 launch rover_description display.launch.py
 
 4) rover_gazebo:
 gazebo launch file: ros2 launch rover_gazebo spawn_rover.launch.py
 
 
 
 
 
 


