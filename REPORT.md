TASK-1:
![rqt graph](media/Screenshot%20from%202026-12-13%2010-17-46.png)

TASK-2:
1. [teleop node] --(topic: cmd_vel, type: Twist)--> [ parameter_bridge node in the ros_gz_bridge package ] --(gz topic: cmd_vel, type: Twist)-->
[DiffDrive  plugin ] --> wheels spin

The teleop node publishes to cmd_vel topic which has linear and angular velocity vectors in its msg. The bridge node translates the ros2 twist msg to gazebo type twist which publishes this to the cmd_vel (gazebo topic). Then the DiffDrive subscribes to cmd_vel and does calculations to spin wheels according to the sent velocities.

2. The DiffDrive plugin listens to the cmd_vel topic (Gazebo one) and calculates how to spin each wheel according to the Twist message.

3. bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
            '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock'
        ],
        output='screen'
    )
So you make an object "Bridge" which is a node of the above Class.
Next the translation channels that are turned on are:
(i) From cmd_vel (ROS topic) to cmd_vel (Gazebo Topic), and the message types are the Twist types of both softwares respectively.
(ii) From odom (Gazebo topic) to odom (ROS topic), and the message types are the Odometer types of both the softwares respectively.
(iii) From clock (Gazebo topic) to clock (ROS topic), and the message types are the Clock types of both the softwares respectively.

4. robot_state_publisher takes the URDF file and makes the 3D model based on the given information (It spawns the rover). It also tracks the joints, so when you rotate the wheels using joint_state_publisher, it changes the position of the wheels, calculates the 3D coordinates of every point and then sends it to Rviz.

5. How the Gazebo clock works is that, its time is not related with real world time in any way. It calculates the physical quantities for everything in a world at discrete time steps, and then once all the calculations are done for one time stamp, it moves to the next one. So basically, the simulation time depends on how many calculations (how heavy the world is) and how fast your computer can do them. Hence it won't match with the normal computer clock that ROS2 normally uses, and thus if use_sim_time is not turned on, there will basically be no coordination between ROS2 and gazebo, and nothing will work.

ros2 topic list:
/clock
/cmd_vel
/joint_states
/odom
/parameter_events
/robot_description
/rosout
/tf
/tf_static

gz topic -1:
/clock
/cmd_vel
/gazebo/resource_paths
/gui/camera/pose
/gui/currently_tracked
/gui/track
/model/rover/tf
/odom
/stats
/world/empty/clock
/world/empty/dynamic_pose/info
/world/empty/pose/info
/world/empty/scene/deletion
/world/empty/scene/info
/world/empty/state
/world/empty/stats
/model/rover/enable
/world/empty/light_config
/world/empty/material_color

The three topics, /clock, /cmd_vel, and /odom exist on both sides because as mentioned above, they talk to each other via the Bridge, between ROS 2 and Gazebo.

![RQT_graph](media/task2_rqt.png)

Link for video : https://drive.google.com/file/d/1v4SD3jSbzkHftYs-DLmUo_by8yXdhoXP/view?usp=sharing







TASK-3:

C1) ![drawing](media/C1drawing.jpeg)
Explanation: The executor can handle only one task at a time. When its running the callback- on_set_mode(), the executor is completely occupied by it, so when it is asked to process a service response from self_check, it is not able to, because on_set_mode hasnt ended yet, but for that to end, it has to process the service response. Hence it gets locked, and gets stuck.

To solve this, instead of a health_check service, I replaced it with a topic, so the mode_server gets a bool value every 0.1 seconds, and then the on_set_mode callback takes action based on the last received bool value. However, the information received is slightly stale in this method.


C2) 
 Result- Exact same as expected results in the given table.
  TERMINAL IMAGES:
  
  ![screenshot_1](media/IMG_0859.jpeg)
  ![screenshot_2](media/IMG_0860.jpeg)
  ![screenshot_3](media/IMG_0861.jpeg)
  ![screenshot_4](media/IMG_0862.jpeg)
  ![screenshot_5](media/IMG_0863.jpeg)
  ![screenshot_6](media/IMG_0864.jpeg)
  
  
  
C3) 
  The reason why the 10% packet loss wasnt working was cuz the computer transfers the data directly through shared memory, instead of ever passing through the network.
  
  
C4) 
BUG 1: 
Symptom: When I ran the launch command, the terminal said: [battery_sensor-1] [WARN] [1797527433.722158985] [battery_sensor]: New subscription discovered on topic 'battery', requesting incompatible QoS. No messages will be sent to it. Last incompatible policy: RELIABILITY
[health_monitor-2] [WARN] [1797527433.723540762] [health_monitor]: New publisher discovered on topic 'battery', offering incompatible QoS. No messages will be received from it. Last incompatible policy: RELIABILITY

Command: ros2 topic info /battery -v

Cause: The publisher (battery_sensor) had BEST_EFFORT mode, while the subscriber (health_monitor) had RELIABLE mode. This configuration is not compatible, because if the publisher itself cant guarantee message transmission, then how can the subscriber guarantee message transmission? 

Fix: Change the battery_sensors mode to RELIABLE.

BUG 2:
Symptom: ros2 topic info /health_status -v showed no subscriber (except for debug nodes).

Command: rqt_graph and ros2 topic list

Cause: In the launch file, for speed_limiter, namespace='rover' was set, which meant that all topics called in it were actually named /rover/topic instead of just /topic. Thus, the names of the topics mentioned in speed_limiter are not the same topics as those mentioned in fake_operator and health_monitor, and so no messages were being sent through these topics.

Fix: delete the line namespace='rover' from the launch file.

BUG 3:
Symptom: ros2 topic echo health_status
 doesnt do anything, and ros2 topic list showed a topic called /clock, but where was it even defined and being used?

Command: rqt_graph showed a /clock topic, with no publisher.

Cause: In the launch file, in health_monitor, parameters=[{'use_sim_time': True}] was present, which doesnt make sense, because we never even defined any separate sim_time or gave /clock any input. So, the node will not even work.

Fix: Delete that line.


C5)
Video Link: https://drive.google.com/file/d/1s0-7_DVhU3KFKH6559y7SW6J79k1SZq4/view?usp=sharing

According to the logs, the coordinates and yaw seems correct for a square, but idk why when its simulating, it doesnt form a perfect square. I asked AI, it told me some things to do, and it improved with that, but still not a square.


  

